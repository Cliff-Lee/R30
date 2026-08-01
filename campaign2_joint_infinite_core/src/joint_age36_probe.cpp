#include <algorithm>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <sstream>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

extern "C" {
  typedef struct _Z3_config* Z3_config; typedef struct _Z3_context* Z3_context;
  typedef struct _Z3_symbol* Z3_symbol; typedef struct _Z3_sort* Z3_sort;
  typedef struct _Z3_ast* Z3_ast; typedef struct _Z3_solver* Z3_solver; typedef int Z3_lbool;
  Z3_config Z3_mk_config(void); void Z3_del_config(Z3_config); Z3_context Z3_mk_context(Z3_config); void Z3_del_context(Z3_context);
  Z3_symbol Z3_mk_string_symbol(Z3_context,const char*); Z3_sort Z3_mk_bool_sort(Z3_context);
  Z3_ast Z3_mk_const(Z3_context,Z3_symbol,Z3_sort); Z3_ast Z3_mk_true(Z3_context); Z3_ast Z3_mk_not(Z3_context,Z3_ast);
  Z3_ast Z3_mk_and(Z3_context,unsigned,Z3_ast const[]); Z3_ast Z3_mk_or(Z3_context,unsigned,Z3_ast const[]);
  Z3_ast Z3_mk_xor(Z3_context,Z3_ast,Z3_ast); Z3_ast Z3_mk_eq(Z3_context,Z3_ast,Z3_ast);
  Z3_solver Z3_mk_solver(Z3_context); void Z3_solver_inc_ref(Z3_context,Z3_solver); void Z3_solver_dec_ref(Z3_context,Z3_solver);
  void Z3_solver_assert(Z3_context,Z3_solver,Z3_ast); Z3_lbool Z3_solver_check_assumptions(Z3_context,Z3_solver,unsigned,Z3_ast const[]);
}
static constexpr int Z3_TRUE=1, Z3_UNDEF=0;
struct ZB { Z3_ast a,b; };

class TraceSolver {
  Z3_context c{}; Z3_sort bs{}; Z3_solver s{}; int N;
  std::vector<std::vector<ZB>> x; std::vector<Z3_ast> tr;
  Z3_ast var(const std::string& n){ return Z3_mk_const(c,Z3_mk_string_symbol(c,n.c_str()),bs); }
  Z3_ast And(Z3_ast a,Z3_ast b){ Z3_ast z[2]={a,b}; return Z3_mk_and(c,2,z); }
  Z3_ast Or(Z3_ast a,Z3_ast b){ Z3_ast z[2]={a,b}; return Z3_mk_or(c,2,z); }
  ZB H(ZB L,ZB C,ZB R){
    return {Z3_mk_xor(c,L.a,And(Or(C.b,R.a),Z3_mk_eq(c,L.b,C.a))),
            Z3_mk_xor(c,L.b,And(Or(R.a,R.b),Z3_mk_eq(c,C.a,C.b)))};
  }
public:
  explicit TraceSolver(int n):N(n){
    Z3_config cfg=Z3_mk_config(); c=Z3_mk_context(cfg); Z3_del_config(cfg);
    bs=Z3_mk_bool_sort(c); s=Z3_mk_solver(c); Z3_solver_inc_ref(c,s);
    x.resize(N);
    for(int t=0;t<N;t++){
      int w=N-t; x[t].resize(w+1);
      for(int j=1;j<=w;j++) x[t][j]={var("a"+std::to_string(t)+"_"+std::to_string(j)),var("b"+std::to_string(t)+"_"+std::to_string(j))};
    }
    ZB center{Z3_mk_true(c),Z3_mk_true(c)};
    for(int t=0;t<N-1;t++) for(int j=1;j<=N-t-1;j++){
      ZB o=H(j==1?center:x[t][j-1],x[t][j],x[t][j+1]);
      Z3_solver_assert(c,s,Z3_mk_eq(c,x[t+1][j].a,o.a));
      Z3_solver_assert(c,s,Z3_mk_eq(c,x[t+1][j].b,o.b));
    }
    for(int t=0;t<N;t++) tr.push_back(Or(x[t][1].a,x[t][1].b));
  }
  ~TraceSolver(){ Z3_solver_dec_ref(c,s); Z3_del_context(c); }
  bool sat(const std::string& w){
    std::vector<Z3_ast> a; a.reserve(w.size());
    for(size_t i=0;i<w.size();i++) a.push_back(w[i]=='1'?tr[i]:Z3_mk_not(c,tr[i]));
    int r=Z3_solver_check_assumptions(c,s,(unsigned)a.size(),a.data());
    if(r==Z3_UNDEF) throw std::runtime_error("Z3 unknown");
    return r==Z3_TRUE;
  }
};

static inline int hi(int z){return z>>1;} static inline int lo(int z){return z&1;}
static int inv(int C,int R,int O){
  int c=hi(C),d=lo(C),e=hi(R),g=lo(R),u=hi(O),v=lo(O);
  int b=v^((e|g)&(c==d)); int a=u^((d|e)&(b==c)); return (a<<1)|b;
}
static int interface_block(char ch){return ch=='0'?1:2;} // 01 or 10
struct LeftState { std::vector<uint8_t> prev, cur; };
static LeftState replay(const std::string& w){
  LeftState st; st.cur={3};
  for(char ch:w){
    std::vector<uint8_t> nw={3,(uint8_t)interface_block(ch)};
    for(size_t j=2;j<=st.cur.size();j++) nw.push_back((uint8_t)inv(st.cur[j-1],st.prev[j-2],nw[j-1]));
    st.prev=std::move(st.cur); st.cur=std::move(nw);
  }
  return st;
}
static std::vector<std::pair<char,LeftState>> zero_tail_steps(const LeftState& st){
  std::vector<std::pair<char,LeftState>> out; size_t n=st.cur.size()-1;
  for(char ch: {'0','1'}){
    std::vector<uint8_t> nw={3,(uint8_t)interface_block(ch)};
    for(size_t j=2;j<=n+1;j++) nw.push_back((uint8_t)inv(st.cur[j-1],st.prev[j-2],nw[j-1]));
    if(nw.back()==0) out.push_back({ch,{st.cur,std::move(nw)}});
  }
  return out;
}
static std::vector<std::string> load_words(const std::string& path){
  std::ifstream f(path); if(!f) throw std::runtime_error("cannot open "+path);
  std::vector<std::string> v; std::string w; while(f>>w) v.push_back(w); return v;
}
static std::string json_escape(const std::string&s){std::string o;for(char c:s){if(c=='\\'||c=='\"')o+='\\';o+=c;}return o;}

int main(int argc,char**argv){
  if(argc<6){std::cerr<<"usage R_DIR KMIN KMAX TARGET_LEN OUT_JSON\n";return 2;}
  std::string dir=argv[1], outpath=argv[5]; int kmin=std::stoi(argv[2]),kmax=std::stoi(argv[3]),target=std::stoi(argv[4]);
  TraceSolver solver(target); std::ofstream out(outpath); if(!out) return 3;
  out<<"{\n  \"target_length\": "<<target<<",\n  \"packets\": [\n";
  bool first_packet=true; uint64_t total_queries=0;
  for(int K=kmin;K<=kmax;K++){
    auto start=std::chrono::steady_clock::now();
    auto words=load_words(dir+"/R"+std::to_string(K)+".txt");
    std::vector<std::pair<std::string,LeftState>> cur; cur.reserve(words.size());
    for(auto&w:words) cur.push_back({w,replay(w)});
    std::vector<size_t> cascade; cascade.push_back(cur.size());
    size_t left_deaths=0,right_deaths=0,multi=0;
    while(!cur.empty() && (int)cur[0].first.size()<target){
      std::vector<std::pair<std::string,LeftState>> nxt;
      for(auto &item:cur){
        auto opts=zero_tail_steps(item.second);
        if(opts.empty()){left_deaths++;continue;}
        if(opts.size()>1) multi++;
        for(auto &op:opts){
          std::string child=item.first+op.first; total_queries++;
          if(solver.sat(child)) nxt.push_back({std::move(child),std::move(op.second)}); else right_deaths++;
        }
      }
      cur=std::move(nxt); cascade.push_back(cur.size());
    }
    auto end=std::chrono::steady_clock::now(); double sec=std::chrono::duration<double>(end-start).count();
    if(!first_packet) out<<",\n"; first_packet=false;
    out<<"    {\"K\": "<<K<<", \"R_count\": "<<words.size()<<", \"cascade\": [";
    for(size_t i=0;i<cascade.size();i++){if(i)out<<",";out<<cascade[i];}
    out<<"], \"left_deaths\": "<<left_deaths<<", \"right_deaths\": "<<right_deaths<<", \"multi_step_states\": "<<multi<<", \"seconds\": "<<sec<<", \"target_survivors\": [";
    for(size_t i=0;i<cur.size();i++){if(i)out<<",";out<<"\""<<json_escape(cur[i].first)<<"\"";}
    out<<"]}";
    out.flush();
    std::cerr<<"K="<<K<<" R="<<words.size()<<" cascade";for(auto z:cascade)std::cerr<<" "<<z;std::cerr<<" sec="<<sec<<"\n";
  }
  out<<"\n  ],\n  \"membership_queries\": "<<total_queries<<"\n}\n";
}

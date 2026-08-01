#include <algorithm>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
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
static constexpr int Z3_L_TRUE=1, Z3_L_UNDEF=0;
struct Block{Z3_ast x,y;};
class Solver{
 Z3_context c{}; Z3_sort bs{}; Z3_solver s{}; int N; std::vector<std::vector<Block>> x; std::vector<Z3_ast> tr;
 Z3_ast var(const std::string&n){return Z3_mk_const(c,Z3_mk_string_symbol(c,n.c_str()),bs);} 
 Z3_ast A(Z3_ast a,Z3_ast b){Z3_ast z[2]={a,b};return Z3_mk_and(c,2,z);} Z3_ast O(Z3_ast a,Z3_ast b){Z3_ast z[2]={a,b};return Z3_mk_or(c,2,z);} 
 Block H(Block L,Block C,Block R){return {Z3_mk_xor(c,L.x,A(O(C.y,R.x),Z3_mk_eq(c,L.y,C.x))), Z3_mk_xor(c,L.y,A(O(R.x,R.y),Z3_mk_eq(c,C.x,C.y))) };}
public:
 Solver(int n):N(n){ Z3_config cfg=Z3_mk_config(); c=Z3_mk_context(cfg); Z3_del_config(cfg); bs=Z3_mk_bool_sort(c); s=Z3_mk_solver(c); Z3_solver_inc_ref(c,s);
  x.resize(N); for(int t=0;t<N;t++){int w=N-t; x[t].resize(w+1); for(int j=1;j<=w;j++) x[t][j]={var("x"+std::to_string(t)+"_"+std::to_string(j)),var("y"+std::to_string(t)+"_"+std::to_string(j))};}
  Block ctr{Z3_mk_true(c),Z3_mk_true(c)}; for(int t=0;t<N-1;t++){int w=N-t-1; for(int j=1;j<=w;j++){Block z=H(j==1?ctr:x[t][j-1],x[t][j],x[t][j+1]);Z3_solver_assert(c,s,Z3_mk_eq(c,x[t+1][j].x,z.x));Z3_solver_assert(c,s,Z3_mk_eq(c,x[t+1][j].y,z.y));}}
  for(int t=0;t<N;t++)tr.push_back(O(x[t][1].x,x[t][1].y));
 }
 ~Solver(){Z3_solver_dec_ref(c,s);Z3_del_context(c);} 
 bool sat(const std::string&w){std::vector<Z3_ast>a; a.reserve(w.size());for(size_t i=0;i<w.size();i++)a.push_back(w[i]=='1'?tr[i]:Z3_mk_not(c,tr[i]));int r=Z3_solver_check_assumptions(c,s,a.size(),a.data());if(r==Z3_L_UNDEF)throw std::runtime_error("unknown");return r==Z3_L_TRUE;}
};
int main(int argc,char**argv){if(argc<3){std::cerr<<"usage MAX OUTDIR\n";return 2;}int M=std::stoi(argv[1]);std::string d=argv[2];std::vector<std::string> prev={""};std::ofstream meta(d+"/incremental_counts.tsv");meta<<"n\tparents\tqueries\tcount\tseconds\n";for(int n=1;n<=M;n++){auto st=std::chrono::steady_clock::now();Solver sol(n);std::vector<std::string>cur;cur.reserve(prev.size()*2);for(auto&w:prev)for(char b:{'0','1'}){std::string u=w+b;if(sol.sat(u))cur.push_back(std::move(u));}auto en=std::chrono::steady_clock::now();double sec=std::chrono::duration<double>(en-st).count();std::ofstream f(d+"/R"+std::to_string(n)+".txt",std::ios::trunc);for(auto&w:cur)f<<w<<'\n';f.close();meta<<n<<'\t'<<prev.size()<<'\t'<<2*prev.size()<<'\t'<<cur.size()<<'\t'<<sec<<'\n';meta.flush();std::cerr<<"n="<<n<<" count="<<cur.size()<<" sec="<<sec<<"\n";prev.swap(cur);} }

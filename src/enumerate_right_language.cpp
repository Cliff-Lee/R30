#include <algorithm>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>

extern "C" {
  typedef struct _Z3_config* Z3_config;
  typedef struct _Z3_context* Z3_context;
  typedef struct _Z3_symbol* Z3_symbol;
  typedef struct _Z3_sort* Z3_sort;
  typedef struct _Z3_ast* Z3_ast;
  typedef struct _Z3_solver* Z3_solver;
  typedef int Z3_lbool;
  Z3_config Z3_mk_config(void);
  void Z3_del_config(Z3_config c);
  Z3_context Z3_mk_context(Z3_config c);
  void Z3_del_context(Z3_context c);
  Z3_symbol Z3_mk_string_symbol(Z3_context c, const char* s);
  Z3_sort Z3_mk_bool_sort(Z3_context c);
  Z3_ast Z3_mk_const(Z3_context c, Z3_symbol s, Z3_sort ty);
  Z3_ast Z3_mk_true(Z3_context c);
  Z3_ast Z3_mk_false(Z3_context c);
  Z3_ast Z3_mk_not(Z3_context c, Z3_ast a);
  Z3_ast Z3_mk_and(Z3_context c, unsigned n, Z3_ast const args[]);
  Z3_ast Z3_mk_or(Z3_context c, unsigned n, Z3_ast const args[]);
  Z3_ast Z3_mk_xor(Z3_context c, Z3_ast a, Z3_ast b);
  Z3_ast Z3_mk_eq(Z3_context c, Z3_ast a, Z3_ast b);
  Z3_solver Z3_mk_solver(Z3_context c);
  void Z3_solver_inc_ref(Z3_context c, Z3_solver s);
  void Z3_solver_dec_ref(Z3_context c, Z3_solver s);
  void Z3_solver_assert(Z3_context c, Z3_solver s, Z3_ast a);
  Z3_lbool Z3_solver_check_assumptions(Z3_context c, Z3_solver s, unsigned n, Z3_ast const assumptions[]);
}

static constexpr int Z3_L_FALSE = -1;
static constexpr int Z3_L_UNDEF = 0;
static constexpr int Z3_L_TRUE = 1;

struct Block { Z3_ast x; Z3_ast y; };

class TraceSolver {
public:
  explicit TraceSolver(int horizon): T(horizon) {
    cfg = Z3_mk_config();
    ctx = Z3_mk_context(cfg);
    Z3_del_config(cfg); cfg = nullptr;
    bool_sort = Z3_mk_bool_sort(ctx);
    solver = Z3_mk_solver(ctx);
    Z3_solver_inc_ref(ctx, solver);

    // Triangle: row t stores j=1..T+1-t. This is the full dependency cone
    // for trace times 0..T-1 at block j=1.
    cells.resize(T);
    for (int t=0; t<T; ++t) {
      int width = T - t;
      cells[t].resize(width + 1); // index 0 unused/fixed center handled separately
      for (int j=1; j<=width; ++j) {
        cells[t][j] = {mk_var("x_"+std::to_string(t)+"_"+std::to_string(j)),
                       mk_var("y_"+std::to_string(t)+"_"+std::to_string(j))};
      }
    }

    Block center{Z3_mk_true(ctx), Z3_mk_true(ctx)};
    for (int t=0; t<T-1; ++t) {
      int out_width = T - (t+1);
      for (int j=1; j<=out_width; ++j) {
        Block L = (j==1) ? center : cells[t][j-1];
        Block C = cells[t][j];
        Block R = cells[t][j+1];
        Block O = H(L,C,R);
        Z3_solver_assert(ctx, solver, Z3_mk_eq(ctx, cells[t+1][j].x, O.x));
        Z3_solver_assert(ctx, solver, Z3_mk_eq(ctx, cells[t+1][j].y, O.y));
      }
    }

    trace.reserve(T);
    for (int t=0; t<T; ++t) {
      Z3_ast args[2] = {cells[t][1].x, cells[t][1].y};
      trace.push_back(Z3_mk_or(ctx, 2, args));
    }
  }

  ~TraceSolver() {
    if (solver) Z3_solver_dec_ref(ctx, solver);
    if (ctx) Z3_del_context(ctx);
  }

  bool sat_prefix(const std::string& w) const {
    std::vector<Z3_ast> a; a.reserve(w.size());
    for (size_t i=0; i<w.size(); ++i) a.push_back(w[i]=='1' ? trace[i] : Z3_mk_not(ctx, trace[i]));
    Z3_lbool r = Z3_solver_check_assumptions(ctx, solver, (unsigned)a.size(), a.data());
    if (r == Z3_L_UNDEF) throw std::runtime_error("Z3 returned unknown");
    return r == Z3_L_TRUE;
  }

private:
  int T;
  Z3_config cfg=nullptr;
  Z3_context ctx=nullptr;
  Z3_sort bool_sort=nullptr;
  Z3_solver solver=nullptr;
  std::vector<std::vector<Block>> cells;
  std::vector<Z3_ast> trace;

  Z3_ast mk_var(const std::string& name) {
    return Z3_mk_const(ctx, Z3_mk_string_symbol(ctx, name.c_str()), bool_sort);
  }
  Z3_ast lor(Z3_ast a, Z3_ast b) {
    Z3_ast args[2]={a,b}; return Z3_mk_or(ctx,2,args);
  }
  Z3_ast land(Z3_ast a, Z3_ast b) {
    Z3_ast args[2]={a,b}; return Z3_mk_and(ctx,2,args);
  }
  Z3_ast eqv(Z3_ast a, Z3_ast b) { return Z3_mk_eq(ctx,a,b); }
  Block H(Block L, Block C, Block R) {
    Z3_ast gate0 = land(lor(C.y,R.x), eqv(L.y,C.x));
    Z3_ast gate1 = land(lor(R.x,R.y), eqv(C.x,C.y));
    return {Z3_mk_xor(ctx,L.x,gate0), Z3_mk_xor(ctx,L.y,gate1)};
  }
};

static void dfs(const TraceSolver& S, int max_n, std::string& prefix,
                std::vector<std::ofstream>& outs, std::vector<uint64_t>& counts,
                uint64_t& queries) {
  int n=(int)prefix.size();
  if (n>0) { outs[n] << prefix << '\n'; counts[n]++; }
  if (n==max_n) return;
  for(char b: {'0','1'}) {
    prefix.push_back(b); queries++;
    if (S.sat_prefix(prefix)) dfs(S,max_n,prefix,outs,counts,queries);
    prefix.pop_back();
  }
}

int main(int argc,char**argv){
  if(argc<3){ std::cerr<<"usage: enumerate_right_language MAX_N OUT_DIR\n"; return 2; }
  int N=std::stoi(argv[1]); std::string dir=argv[2];
  TraceSolver S(N);
  std::vector<std::ofstream> outs(N+1);
  for(int n=1;n<=N;n++) outs[n].open(dir+"/R"+std::to_string(n)+".txt");
  std::vector<uint64_t> counts(N+1,0); uint64_t queries=0; std::string p;
  auto start=std::chrono::steady_clock::now();
  dfs(S,N,p,outs,counts,queries);
  auto end=std::chrono::steady_clock::now();
  double sec=std::chrono::duration<double>(end-start).count();
  std::ofstream meta(dir+"/counts.tsv");
  meta<<"n\tcount\n";
  for(int n=1;n<=N;n++) meta<<n<<"\t"<<counts[n]<<"\n";
  meta<<"# queries\t"<<queries<<"\n# seconds\t"<<sec<<"\n";
  std::cerr<<"done N="<<N<<" queries="<<queries<<" seconds="<<sec<<" R_N="<<counts[N]<<"\n";
}

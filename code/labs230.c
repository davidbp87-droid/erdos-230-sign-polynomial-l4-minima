// Exact minimum S(n)=sum_{k>=1} c_k^2 over sign vectors length n,
// c_k = aperiodic autocorrelation. ||P||_4^4 = n^2 + 2 S(n) for
// P(z)=sum a_i z^i, a_i=+-1. Exhaustive, a_{n-1}=+1 fixed (global sign),
// counts reported for all 2^n sign vectors.
#include <stdio.h>
#include <stdint.h>
#include <limits.h>
int main(){
 for(int n=2;n<=30;n++){
  long best=LONG_MAX; long long cnt=0; uint32_t wit=0;
  uint32_t total=1u<<(n-1);
  for(uint32_t x=0;x<total;x++){
   uint32_t bits=x|(1u<<(n-1));
   long S=0;
   for(int k=1;k<n;k++){
     uint32_t d=(bits ^ (bits>>k)) & ((n-k==32)?0xFFFFFFFFu:((1u<<(n-k))-1));
     int c=(n-k)-2*__builtin_popcount(d);
     S+=(long)c*c;
     if(S>=best && !(S==best)) { /* cannot improve; may still tie only if rest 0 */ }
     if(S>best) break;
   }
   if(S<best){best=S;cnt=1;wit=bits;} else if(S==best) cnt++;
  }
  printf("n=%d Smin=%ld minimisers_all=%lld witness=",n,best,2*cnt);
  for(int i=0;i<n;i++) printf("%c",(wit>>i&1)?'+':'-');
  printf(" L4fourth=%ld merit=%ld/%ld\n", (long)n*n+2*best, (long)n*n, 2*best);
  fflush(stdout);
 }
 return 0;
}

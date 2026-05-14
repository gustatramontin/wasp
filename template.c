
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdbool.h>
#include <string.h>

#define PI 3.14159265358979323846
#define E 2.71828182845904523536

#define MIN(a,b) (((a)<(b))?(a):(b))
#define MAX(a,b) (((a)>(b))?(a):(b))

#define FOR(i, a, b) for (int i=(a); i<(b); i++)

#define print_arr(arr, n) do { \
  printf("%d", (arr)[0]);      \
  for (int i=1; i<(n); i++) {  \
    printf(", %d", (arr)[i]);  \
  }                            \
  printf("\n");                \
} while (0)

typedef long long ll;

int main() {
  return 0;
}

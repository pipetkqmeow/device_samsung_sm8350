typedef unsigned long u64;
extern void km_ctor(void *self, int level) __asm__("_ZN14keymasterutils14KeymasterUtilsC1E26keymaster_security_level_t");
extern int km_spu_init(void *self) __asm__("_ZN14keymasterutils14KeymasterUtils8spu_initEv");
extern void km_dtor(void *self) __asm__("_ZN14keymasterutils14KeymasterUtilsD1Ev");
static inline long sc1(long n,long a){register long x0 __asm__("x0")=a;register long x8 __asm__("x8")=n;__asm__ volatile("svc #0":"+r"(x0):"r"(x8):"memory");return x0;}
static inline long sc2(long n,long a,long b){register long x0 __asm__("x0")=a;register long x1 __asm__("x1")=b;register long x8 __asm__("x8")=n;__asm__ volatile("svc #0":"+r"(x0):"r"(x1),"r"(x8):"memory");return x0;}
static inline long sc3(long n,long a,long b,long c){register long x0 __asm__("x0")=a;register long x1 __asm__("x1")=b;register long x2 __asm__("x2")=c;register long x8 __asm__("x8")=n;__asm__ volatile("svc #0":"+r"(x0):"r"(x1),"r"(x2),"r"(x8):"memory");return x0;}
struct ts { long s, ns; };
__attribute__((used)) void start_c(unsigned long *sp){
    long argc = (long)sp[0];
    char **argv = (char **)(sp + 1);
    if (argc < 2) sc1(94, 126);
    struct ts t = {1, 500000000L};
    sc2(101, (long)&t, 0);
    unsigned long obj[32] __attribute__((aligned(16)));
    km_ctor(obj, 2);
    km_spu_init(obj);
    km_dtor(obj);
    char **envp = &argv[argc + 1];
    sc3(221, (long)argv[1], (long)&argv[1], (long)envp);
    sc1(94, 127);
    for(;;) {}
}
__attribute__((naked,noreturn)) void _start(void){
    __asm__ volatile("mov x0, sp\n\tbl start_c\n\t");
}

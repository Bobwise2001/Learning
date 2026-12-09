// High level code
// Assume C,A and B are all square matrices with size of 32x32
//void mm(double c[][], double a[][], double b[][]) {
//    size_t i, j, k;
//    for(i=0; i<32; i=i+1)
//        for(j=0; j<32; j=j+1)
//            for(k=0; k<32; k=k+1)
//                c[i][j] = c[i][j] + a[i][k]*b[k][j];
//}

mm:
    addi    x28, x0, 32     // x28=32(row size/loop end)
    addi    x5, x0, 0       // i=0; initialize 1st for loop
L1:
    addi    x6, x0, 0       // j=0; initialize 2nd for loop
L2:
    addi    x7, x0, 0       // k=0; initialize 3nd for loop
    // Get c[i][j]
    slli    x30, x5, 5      // x30=i*32  (32 is the size of c's row)
    add     x30, x30, x6    // x30=i*32 + j
    slli    x30, x30, 3     // x30=byte off set of [i][j]
    add     x30, x10, x30   // x30=byte address of c[i][j]
    fld     f0, 0(x30)      // f0=8 bytes of c[i][j]
L3:
    // Get b[k][j]
    slli    x29, x7, 5      // x29=k*32  (32 is the size of c's row)
    add     x29, x29, x6    // x29=k*32 + j
    slli    x29, x29, 3     // x29=byte off set of [k][j]
    add     x29, x12, x29   // x29=byte address of b[k][j]
    fld     f1, 0(x29)      // f1=8 bytes of b[k][j]
    // Get a[i][k]
    slli    x29, x5, 5      // x29=i*32  (32 is the size of c's row)
    add     x29, x29, x7    // x29=i*32 + k
    slli    x29, x29, 3     // x29=byte off set of [i][k]
    add     x29, x11, x29   // x29=byte address of a[i][k]
    fld     f2, 0(x29)      // f2=8 bytes of a[i][k]

    // With data loaded, we now do floating point operations
    fmul.d  f1, f2, f1      // f1=a[i][k] * b[k][j]
    fadd.d  f0, f0, f1      // f0=c[i][k]+a[i][k]*b[k][j]
    
    // The final block increments the index k and loops back if necessary(if k<32)
    addi    x7, x7, 1       // k+=1
    bltu    x7, x28, L3     // if(k<32) go to L3
    fsd     f0, 0(x30)      // c[i][j] = f0

    // Tails of the outer 2 loops:
    addi    x6, x6, 1       // j+=1
    bltu    x6, x28, L2     // if(j<32) go to L2
    addi    x5, x5, 1       // i+=1
    bltu    x5, x28, L1     // if(i<32) go to L1
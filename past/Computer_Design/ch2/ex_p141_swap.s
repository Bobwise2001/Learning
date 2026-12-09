// high-level code
//void swap(int v[], size_t k) {
//    int temp;
//    temp = v[k];
//    v[k] = v[k+1];
//    v[k+1] = temp;
//}

// General steps:
// 1. allocate registers to program variables
// 2. produce the body code
// 3. preserve registers across the procedure invocation

// Register allocation for swap
// x10<=v, x11<=k, x5<=temp (Recall: x10-17 are for arguments/results
// x5-7 are temporary registers, not reserved)

swap:
    slli    x6, x11, 2      // x6=k*4
    add     x6, x10, x6     // x6=v+k*4
    lw      x5, 0(x6)       // x5(temp)=v[k]
    lw      x7, 4(x6)       // x7=v[k+1]
    sw      x7, 0(x6)       // v[k]=v[k+1]
    sw      x5, 4(x6)       // v[k+1]=v[k]
    jalr    0x, 0(x1)       // return to the caller
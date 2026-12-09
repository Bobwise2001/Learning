// high-level code
//void sort (int v[], size_t int n) {
//    size_t i, j;
//    for (i=0; i<n; i+=1) {
//        for(j=i-1; j>=0 && v[j]>v[j+1]; j-=1) {
//            swap(v,j);
//        }
//    }
//}

// Register allocation for sort:
// x10<=v, x11<=n, x19<=i, x20<=j

sort:
    // saving registers(x1, x22, x21, x20, x19)
    // Note: here, procedure "sort" needs to save these reserved registers, as a callee
    addi    sp, sp, -20     // allocate space for 5 items on stack
    sw      x1, 16(sp)      // save return address on stack
    sw      x22, 12(sp)     // save x22 on stack
    sw      x21, 8(sp)      // save x21 on stack
    sw      x20, 4(sp)      // save x20 on stack
    sw      x19, 0(sp)      // save x19 on stack
    // move parameters
    addi    x21, x10, 0     // copy parameter x10 into x21    
    addi    x22, x11, 0     // copy parameter x11 into x22

    addi    x19, x0, 0      // i=0 (the first part of the for statement)
for1tst:
    bge     x19, x22, exit1 // go to exit1 if x19>=x11(i>=n)

    addi    x20, x19, -1    // j=i-1
for2tst:
    blt     x20, x0, exit2  // go to exit2 if x20(j)<0
    slli    x5, x20, 2      // x5=j*4
    add     x5, x21, x5     // x5=v+j*4
    lw      x6, 0(x5)       // x6=v[j]
    lw      x7, 4(x5)       // x7=v[j+1]
    ble     x6, x7, exit2   // go to exit2 if v[j]<=v[j+1]

    // passing parameters in sort
    addi    x10, x21, 0     // first swap parameter is v
    addi    x11, x20, 0     // second swap parameter is j
    jal     x1, swap        // call the procedure "swap"

    addi    x20, x20, -1    // j-=1
    jal     x0, for2tst     // branch to test of inner loop
    
exit2:
    addi    x19, x19, 1     // i+=1 (the last part of the for statement)
    jal     x0, for1tst     // branch to test of outer loop
exit1:
    // restoring registers(x1, x22, x21, x20, x19)
    lw      x19, 0(sp)      // restore x19 from stack
    lw      x20, 4(sp)      // restore x20 from stack
    lw      x21, 8(sp)      // restore x21 from stack
    lw      x22, 12(sp)     // restore x22 from stack
    lw      x1, 16(sp)      // restore return address from stack
    addi    sp, sp, 20      // deallocate space for 5 items on stack

    jalr    x0, 0(x1)       // return to the caller
// high-level code:
//int fact (int n) {
//    if (n<1) return (1);
//        else    return (n * fact(n-1));
//}

// the compiled program starts with the label  of the procedure and then
// saves two registers on te stack: the return address and x10:
fact:
    addi    sp, sp, -8      // allocate space for 2 items in stack
    sw      x1, 4(sp)       // save the return address in stack (x1 is the register for return address)
    sw      x10, 0(sp)      // save the argument n (x10 is a register for arguments)

    addi    x5, x10, -1     // x5=n-1
    bge     x5, x0, L1      // if(n-1)>=0, skip to L1

    addi    x10, x0, 1      // return 1
    addi    sp, sp, 8       // deallocate space for 2 items in stack
    jalr    x0, 0(x1)       // return to caller

L1:
    addi    x10, x10, -1    // argument n decreases by 1
    jal     x1, fact        // call fact with (n-1)

    addi    x6, x10, 0      // x6=return value(result) of fact(n-1)
    lw      x10, 0(sp)      // restore argument n
    lw      x1, 4(sp)       // restore the return address
    addi    sp, sp, 8       // deallocate space for 2 items in stack

    mul     x10, x10, x6    // return value=argument(n) * fact(n-1)

    jalr    x0, 0(x1)       // return to  the caller
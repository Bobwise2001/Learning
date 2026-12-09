// high-level code
//void strcpy (char x[], char y[])
//{
//    size_t i;
//    i = 0;
//    while ((x[i]=y[i])!='\0') // copy&test byte
//        i+=1;
//}

// assume x's base address in x10, y's in x11
// while i is in x19 (a reserved register)
strcpy:
    addi    sp, sp, -4      // adjust stack for 1 more items
    sw      x19, 0(sp)      // save x19, a reserved register
    // Note: since strcpy is a leaf procedure/function, we can use
    // a temporary register rather than x19(a reserved one) to store i
    // and we don't need to save that temporary register on stack, because
    // strcpy isn't a caller, thus doesn't need to store non-reserved temporary registers.
    add     x19, x0, x0     // initialize i = 0
L1:
    add     x5, x11, x19    // x5 now stores the address of y[i]
    lbu     x6, 0(x5)       // x6=y[i]

    add     x7, x10, x19    // x7 now stores the address of x[i]
    sb      x6, 0(x7)       // x[i]=y[i]
    beq     x6, x0, L2      // if y[i]=0, exits

    addi    x19, x19, 1     // i=i+1
    jal     x0, L1          // go to L1 (note, if we don't need to store the return address,
                            // we simply use x0, which is hard-wired to 0)
L2:
    lw      x19, 0(sp)      // restore old x19 from stack
    addi    sp, sp, 4       // deallocate space for 1 item from stack
    jalr    x0, 0(x1)       // return to the caller    
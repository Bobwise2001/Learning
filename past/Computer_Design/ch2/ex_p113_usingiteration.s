// high-level code
//int sum (int n, int acc) {
//    if (n>0)
//        return sum(n-1, acc+n);
//    else    
//        return acc;
//}

// assume x10=n, x11=acc, and the result goes to x12
sum:
    ble     x10, x0, sum_exit   // go to sum_exit if n<=0
    add     x11, x11, x10       // add n to acc
    addi    x10, x10, -1        // x10=n-1
    jal     x0, sum             // jump to sum
sum_exit:
    addi    x12, x11, 0         // return value acc
    jalr    x0, 0(x1)           // return to caller

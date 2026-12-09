# factorial recursive function call
# high-level code
#int factorial(int n) {
#    if(n<=1)
#        return 1;
#    else
#        return (n*factorial(n-1));
#}

factorial: 
    addi    $sp, $sp, -8    # make room on stack
    sw      $a0, 4($sp)     # store $a0(as caller, later callee may modify $sp, thus we need to store nonpreserved $a0)
    sw      $ra, 0($sp)     # store $ra(as calle, we need to store preserved $ra)
    
    addi    $t0, $0, 2      # $t0=2
    slt     $t0, $a0, %t0   # $t0 indicates whether n<=1
    beq     $t0, $0, else   # no: goto else
    addi    $v0, $0, 1      # yes: return 1
    addi    $sp, $sp, 8     # deallocate callee's  stack
    jr      $ra             # return
else:
    addi    $a0, $a0, -1    # n=n-1
    jal     factorial       # recursive call
    
    lw      $ra, 0($sp)     # restore $ra
    lw      $a0, 4($sp)     # restore $a0
    addi    $sp, $sp, 8     # deallocate callee's stack
    mul     $v0, $a0, $v0   # return value = n*factorial(n-1)
    jr      $ra             # return
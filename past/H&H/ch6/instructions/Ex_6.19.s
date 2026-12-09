# while loop
# high-level code
#int pow=1;
#int x=0;
#
#while(pow!=128) {
#    pow = pow*2
#    x=x+1;
#}

# $s0 = pow, $s1=x
    addi    $s0, $0, 1      # pow=1
    addi    $s1, $0, 1      # x=1

    addi    $t0, $0, 128    # t0=128, for comparison
while:
    beq     $s0, $t0, done  # if pow==128, exit whileloop
    sll     $s0, $s0, 1     # pow=pow*2
    addi    $s1, $s1, 1     # x=x+1
    j       while
done:
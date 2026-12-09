# use slt to implement a loop:
# high-level code:
#int sum=0;
#for(i=1; i<101; i=i*2)
#    sum=sum+i;

# MIPS assembly code

# $s0=i $s1=sum
    addi    $s1, $s0, 0     # sum=0
    addi    $s0, $s0, 0     # i=0
    addi    $t0, $s0, 101   # $t0=101

loop:
    slt     $t1, $s0, $t0   # if i<101, set $t1=1, else set $t1=0
    beq     $t1, $0, done   # if $t1=0, exit the loop
    add     $s1, $s1, $s0   # sum=sum+i
    sll     $s0, $s0, 1     # i=i*2
    j       loop
done:
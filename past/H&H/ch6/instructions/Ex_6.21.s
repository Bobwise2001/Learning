# accessing arrays
# high-level code
#int array[5];
#array[0]=array[0]*8;
#array[1]=array[1]*8;

# $s0=base address of array
    lui $s0, 0x1000         # $s0=0x10000000
    ori $s0, $s0, 0x7000    # $s0=0x10007000

    lw  $t1, 0($s0)         # $t1=array[0]
    sll $t1, $t1, 3         # $t1=$t1<<3=$t1*8
    sw  $t1, 0($s0)         # array[0]=$t1

    lw  $t1, 4($s0)         # $t1=array[1]
    sll $t1, $t1, 3         # $t1=$t1<<3=$t1*8
    sw  $t1, 4($s0)         # array[1]=$t1
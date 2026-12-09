# high-level code
#char chararray[10]:
#int i;
#for(i=0; i!=10; i=i+1)
#    chararray[i]=chararray[i]-32;

# $s0=base address of chararray, $s1=i
    addi    $s1, $0, $0     # i=0
    addi    $t0, $0, 10     # $t0=10

loop:
    beq     $s1, $t0, done  # if(i==10) exit for loop
    add     $t1, $s0, $s1   # $t1=base address + i(t1 stores the address of chararray[i])
    lb      $t2, 0($t1)     # $t2=chararray[i]
    addi    $t2, $t2, -32   # $t2=chararray[i]-32
    sb      $t2, 0($t1)     # chararray[i]=chararray[i]-32
    addi    $s1, $s1, 1     # i=i+1
    j       loop            # repeat
done:
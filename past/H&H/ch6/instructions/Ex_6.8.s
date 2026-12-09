lw $s0, 0($0)       #read data word 0 into $s0
lw $s1, 8($0)       #read data word 2 into $s1
lw $s2, 0xC($0)     #read data word 3 into $s2
sw $s3, 4($0)       #write $s3 to data word 1
sw $s4, 0x20($0)    #write $s4 to data word 8
sw $s5, 400($0)     #write $s5 to data word 100(=400/4)
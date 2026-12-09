# calculate the branch target address

    beq     $t0, $0, else       # 0xA4
    addi    $v0, $0, 1          # 0xA8
    addi    $sp, $sp, 8         # 0xAC
    jr      $ra                 # 0xB0
else:
    addi    $a0, $a0, -1        # 0xB4
    jal     factorial           # 0xB8
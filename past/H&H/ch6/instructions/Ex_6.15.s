#Unconditional Branching using jr

    addi    $s0, $0, 0x2010     # 0x00002000    $s0=0x2010
    jr      $s0                 # 0x00002004    jump to 0x00002010
    addi    $s1, $0, 1          # 0x00002008    not executed
    sra     $s1, $s1, 2         # 0x0000200c    not executed
    lw      $s3, 44($s1)        # 0x00002010    executed after jr instruction(read from word($s1/4 + 11) to $s3)
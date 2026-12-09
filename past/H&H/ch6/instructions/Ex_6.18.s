# switch/case statement
# high-level code
# switch(amout){
#    case 20:    fee=2;break;
#    case 50:    fee=3;break;
#    case 100:   fee=5;break;
#    default:    fee=0;
#}

# equivalent high-level code
#if      (amount==20)    fee=2;
#else if (amount==50)    fee=3;
#else if (amount==100)   fee=5;
#else                    fee=0;

# $s0=amount, $s1=fee
case20:
    addi    $t0, $0, 20         # t0=20
    bne     $s0, $t0, case50    # if amount!=20, skip to case50

    addi    $s1, $0, 2          # if so, fee=2
    j       done                # and break out of case

case 50:
    addi    $t0, $0, 50         # t0=50
    bne     $s0, $t0, case100   # if amount!=50, skip to case100

    addi    $s1, $0, 3          # if so, fee=3
    j       done                # and break out of case

case 100:
    addi    $t0, $0, 100        # t0=100
    bne     $s0, $t0, default   # if amount!=100, skip to default

    addi    $s1, $0, 5          # if so, fee=5
    j       done                # and break out of case

default:
    addi    $s1, $0, $0         # fee=0

done:
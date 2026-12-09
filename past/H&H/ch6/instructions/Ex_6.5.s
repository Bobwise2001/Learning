#high-level code
#a=b+c-d;

# $s0=a, $s1=b, $s2=c, $s3=d

    sub $t0, $s2, $s3   # t=c-d
    add $s0, $s1, $t0   # a=b+t
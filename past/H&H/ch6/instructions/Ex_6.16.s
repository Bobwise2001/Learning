#if statement
#high-level code
#if(i==j)
#   f=g+h;

#f=f-i;

# $s0=f, $s1=g, $s2=h, $s3=i, $s4=j
    bne $s3, $s4, L1    #if i!=j, skip if block
    add $s0, $s1, $s2   #if block:f=g+h
L1:
    sub $s0, $s0, $s3   #f=f-1
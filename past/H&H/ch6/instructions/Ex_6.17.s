# if/else statement
# high-level code
# if(i==j)
#   f=g+h;
# else
#   f=f-i;

# $s0=f, $s1=g, $s2=h, $s3=i, $s4=j
    bne     $s3, $s4, else  # if i!=j, branch to else
    add     $s0, $s1, $s2   # if block: f=g+h
    jump    L2              # skip past the else block
else:
    sub     $s0, $s0, $s3   # else block: f=f-i    
L2:
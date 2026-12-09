# simple FUNCTION CALL
# high-level code
#int main() {
#    simple();
#    ...
#}
#
#//void means the fuction returns no value
#void simple() {
#    return;
#}

main:   
    jal simple      # 0x00400200    call fuction, by jump-and-link
    ...             # 0x00400204

simple:
    jr  $ra         # 0x00401020    return
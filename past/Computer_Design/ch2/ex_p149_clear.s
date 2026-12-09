// Array Version
// high-level code:
//clear1(int array[], size_t size) {
//    size_t i;
//    for(i=0; i<size; i+=1)
//        array[i]=0;
//}

    addi    x5, x0, 0       // i=0
loop1:
    slli    x6, x5, 2       // x6=i*4
    add     x7, x10, x6     // x7 = address of array[i]
    sw      x0, 0(x7)       // array[i]=0
    addi    x5, x5, 1       // i+=1
    blt     x5, x11, loop1  // if(i<size) go to loop1

// Pointer Version
// high-level code:
//clear2(int *array, size_t size) {
//    int *p;
//    for(p=&array[0]; p<&array[size]; p=p+1)
//        *p=0;
//}
    addi    x5, x10, 0      // p = address of array[0]
    slli    x6, x11, 2      // x6 = size*4
    add     x7, x10, x6     // x7 = address of array[size]
loop2:
    sw      x0, 0(x5)       // Memory[p]=0
    addi    x5, x5, 4       // p=p+4
    bltu    x5, x7, loop2   // if(p<&array[size]) go to loop2
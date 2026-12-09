module imem (input  logic [5:0]     a,
            output  logic [31:0]    rd);

    logic [31:0] RAM[63:0]; // 64-word X 32-bit array

    initial
        $readmemh("memfile.dat", RAM);
    
    assign rd=RAM[a]; // word aligned
endmodule
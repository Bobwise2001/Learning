module dmem (input  logic           clk, we,
            input   logic [31:0]    a, wd,
            output  logic [31:0]    rd);

    logic [31:0] RAM[63:0]; // 64-word X 32-bit array
    
    // combinational read logic
    assign rd=RAM[a[31:2]]; // word aligned (a[31:2] : index into the RAM array)

    // sequential write logic (only write on positive clock edge)
    always_ff@(posedge clk)
        if(we) RAM[a[31:2]] <= wd;
endmodule
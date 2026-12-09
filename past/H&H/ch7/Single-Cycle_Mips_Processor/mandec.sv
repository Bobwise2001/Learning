module maindec  (input  logic [5:0] funct,
                input   logic [1:0] aluop,
                output  logic [2:0] alucontrol);

    logic [8:0] controls;

    assign {regwrite, regdst, alusrc, branch, memwrite, memtoreg, jump, aluop} = controls;

    always_comb
        case(op)
            6'b000000:  controls<=9'b110000010; // R-type
            6'b100011:  controls<=9'b101001000; // lw
            6'b101011:  controls<=9'b001010000; // sw
            6'b000100:  controls<=9'b000100001; // beq
            6'b001000:  controls<=9'b101000000; // addi
            6'b000010:  controls<=9'b000000100; // j
            default:    controls<=9'bxxxxxxxxx; // illegal op
            // recall: we use '?' to indicate don't cares
        endcase
endmodule
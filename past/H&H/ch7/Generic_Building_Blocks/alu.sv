module alu #(parameter N=32)
            (input  logic [N-1:0] a, b
            input   logic [2:0] f,
            output  logic [N-1:0] y);
    
    logic bb;

    // assign bb, based on f[2]
    assign bb = f[2] ? b : ~b;

    // calculate sum/difference, cout
    logic [N-1:0] s;
    logic cout;
    // Note: if we want to use a different parameter, (e.g. 16-bit numbers)
    // we shall use adder#(16), for example.
    adder#(N) addorsubstract(a, b, f2, s, cout);
    
    // calculate stl, by zero-extension
    logic [N-1:0] slt;
    slt = s[N-1];

    // choose the output funct, based on f[1:0] 
    always_comb
    case(f[2:0])
        3'b?00:     y <= a&bb;
        3'b?01:     y <= a|bb;
        3'b?10:     y <= s;
        3'b111:     y <= slt;
        default:    y <= 0;    
    endcase
endmodule
module adder#(parameter N=8)// 8-bit numbers' adder, by default
            (input  logic [N-1:0] a, b,
            input   logic cin,
            input   logic [N-1:0] s,
            output  logic cout);
    assign (cout, s) = a + b + cin;
endmodule
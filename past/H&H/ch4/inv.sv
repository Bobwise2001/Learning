module inv(input logic [3:0] a,
           output logic [3:0] y);
  
  assign y = ~a;
endmodule

//We'll consistently use the little-endian order, [N-1:0] in SystemVerilog
module flop(input	logic clk,
            input	logic [3:0] d,
            output	logic [3:0] q);
  
  always_ff@(posedge clk)
    q<=d;// '<=': nonblocking assignment
  		 // 'q<=d' pronounced "q gets d"
endmodule
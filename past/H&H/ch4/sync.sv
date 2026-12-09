module sync(input	logic clk,
            input	logic d,
            output	logic q);
  // a single 'always' statement can be used to describe multiple
  // pieces of hardware.
  
  logic n1;
  
  always_ff@(posedge clk)
    begin
      n1 <= d;
      q	<= n1;
    end
endmodule
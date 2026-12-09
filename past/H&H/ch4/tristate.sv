module tristate(input	logic [3:0] a,
                input	logic en,
                output	tri	[3:0] y);
  
  assign y = en ? a : 4'bz;// 4'bz: a four-bits-sized floating value with base 2
endmodule
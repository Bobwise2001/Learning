// A testbench in an HDL module that is used
// to test another module, called the device under test(DUT).
// A testbench is simulated the same as other HDL modules,
// but they are not synthesizeable.
module testbench1();
  logic a, b, c, y;
  
  //instantiate device under test(DUT)
  sillyfunction dut(a, b, c, y);
  
  //apply inputs one at a time
  initial begin// we use blocking assignments and delays
    a=0; b=0; c=0;	#10;
    c=1;			#10;
    b=1; c=0;		#10;
    c=1;			#10;
    a=1; b=0; c=0;	#10;
    c=1;			#10;
    b=1; c=0;		#10;
    c=1;			#10;
  end
endmodule

// drawback: users need to check the results by inspection.

// a better approach: use a self-checking testbench instead.
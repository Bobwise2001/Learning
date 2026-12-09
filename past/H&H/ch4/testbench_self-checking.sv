module testbench2();
  logic a, b, c, y;
  
  //instantiate device under test
  sillyfuction dut(a, b, c, y);
  
  // apply inputs one at a time
  //cheking results
  initial begin
    a=0; b=0; c=0; #10;	//000
    assert(y===1) else $error("000 failed.");
    c=1; #10;			//001
    assert(y===0) else $error("001 failed.");
    b=1; c=0; #10;		//010
    assert(y===0) else $error("010 failed.");
    c=1; #10;			//011
    assert(y===0) else $error("011 failed.");
    a=1; b=0; c=0; #10;	//100
    assert(y===1) else $error("100 failed.");
    c=1; #10;			//101
    assert(y===1) else $error("101 failed.");
    b=1; c=0; #10;		//110
    assert(y===0) else $error("110 failed.");
    c=1; #10;			//111
    assert(y===0) else $error("111 failed.");
  end
endmodule

// drawback: writing code for each test vector is tedious.
	// Recal: 'test vectors' are the input and desired output patters.

// an even better approach:
// to place the test vectors in a separate file.
// the testbench simply reads the test vectors from the file,
// applies the input test vectors to the DUT,
// waits, checks whether the outputs match.
// repeat until reaching the end of the test vectors file.
module testbench3():
  logic			clk, reset;
  logic			a, b, c, y, yexpected;
  logic	[31:0]	vectornum, errors;
  logic [3:0]	testvectors[10000:0];
  
  // instantiate device under test(DUT)
  sillyfuction dut(a, b, c, y);
  
  // generate clock
  always
    begin
      clk=1;#5;clk=0;#5
    end
  
  // at start of test, load vectors(from the test vector file)
  // and pulse reset
  initial
    begin
      $readmemb("example.tv", testvectors);
      // '$readmemb' reads a file of binary numbers,
      // while '$readmemh' reads one of hexadecimal numbers.
      vectornum=0; errors=0;
      reset=1;#27;reset=0;
    end
  
  // apply test vectors on rising edge of clk
  always@(posedge clk)
    begin
      #1; {a, b, c, yexpected} = testvectors[vectornum];
    // the '#1' delay here is to avoid any confusion if clock and
    // data change simultaneously.
    end
  
  // check results on falling edge of clk
  always@(negedge clk)
    if(~reset) begin // skip during reset
      if(y!==yexpected) begin// check result
        $display("Error: inputs=%b", {a, b, c});
        $display(" outputs=%b (%b expected)", y, yexpected);
        // '$display' is a system task to print in the simulator window
        errors=errors+1;
      end
      vectornum = vectornum+1;
      if(testvectors[vectornum]===4'bx) begin
     	//chech finishes when we handle an invalid 4-bit test vector
        $display("%d tests completed with %d errors",
                 vectornum, errors);
        $finish;
      end
    end
endmodule

// Note1: Although the clock and reset aren't necessary to test CL,
// thay are included in this example testbench, because they
// are important to testing a sequential DUT.

// Note2: Testbench using test-vector file is overkill for such 
// a simple circuit.
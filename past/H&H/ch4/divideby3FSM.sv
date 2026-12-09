module divideby3FSM(input	logic clk,
                    input	logic reset,
                    output	logic y);
  typedef enum logic [1:0] {S0, S1, S2} statetype;// with default numerical order
  // if we apply one-hot encoding, we can use:
  // typedef enum logic[2:0] {S0=3'b001, S1=3'b010, S2=3'b100} statetype;
  statetype [1:0] state, nextstate;
  
  // state register
  always_ff@(posedge clk)
    if(reset) 	state<=S0;
  	else		state<=nextstate;
  
  // next state logic
  always_comb
    case(state)
      S0:		nextstate<=S1;
      S1:		nextstate<=S2;
      S2:		nextstate<=S0;
      default:	nextstate<=S0;
    endcase
  
  // output logic
  assign y = (state==S0);
endmodule
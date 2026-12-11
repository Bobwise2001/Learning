import java.awt.Color;
import java.awt.Graphics;
import java.util.ArrayList;

public class DrawGraphics {
    ArrayList<Bouncer> bouncers = new ArrayList<Bouncer>();
    ArrayList<StraightMover> straightMovers = new ArrayList<StraightMover>();
    ArrayList<Mover> movers = new ArrayList<Mover>();

    /** Initializes this class for drawing. */
    public DrawGraphics() {
        Rectangle b_box = new Rectangle(15, 20, Color.RED);
        Oval b_oval = new Oval(15, 20, Color.RED);
        Rectangle s_box = new Rectangle(15, 20, Color.GREEN);
        Oval s_oval = new Oval(15, 20, Color.GREEN);

        movers.add(new Bouncer(100, 170, b_box));
        movers.add(new Bouncer(50, 40, b_oval));
        movers.add(new StraightMover(10, 20, s_box));
        movers.add(new StraightMover(70, 50, s_oval));

        movers.get(0).setMovementVector(3, 1);
        movers.get(1).setMovementVector(-3, -1);
        movers.get(2).setMovementVector(2, 1);
        movers.get(3).setMovementVector(-3, 2);
    }

    /** Draw the contents of the window on surface. */
    public void draw(Graphics surface) {
        for (Mover mover: movers) {
            mover.draw(surface);
        }
    }
}
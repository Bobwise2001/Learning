import java.awt.Color;
import java.awt.Graphics;
import java.util.ArrayList;

public class DrawGraphics {
    //BouncingBox box;
    ArrayList<BouncingBox> boxes = new ArrayList<BouncingBox>();
    
    /** Initializes this class for drawing. */
    public DrawGraphics() {
        //box = new BouncingBox(200, 50, Color.RED);
        BouncingBox newbox = new BouncingBox(200,50, Color.GREEN);
        newbox.setMovementVector(-1, 1);
        boxes.add(newbox);
        newbox = new BouncingBox(50,200, Color.RED);
        newbox.setMovementVector(1, -1);
        boxes.add(newbox);
        newbox = new BouncingBox(100,100, Color.PINK);
        newbox.setMovementVector(1, 1);
        boxes.add(newbox);
    }

    /** Draw the contents of the window on surface. Called 20 times per second. */
    public void draw(Graphics surface) {
        surface.drawLine(50, 50, 250, 250);
        surface.drawArc(50, 50, 100, 100, 0, 270);
        surface.fillArc(200, 200, 100, 100, 0, 360);
        for (BouncingBox box:boxes){
            box.draw(surface);
        }
    }
} 
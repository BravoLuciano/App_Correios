import javax.swing.*;
import java.awt.*;

public class SemaforoApp extends JPanel {

    private int state = 0;

    public SemaforoApp() {
        Timer timer = new Timer(1000, e -> changeLight());
        timer.start();
    }

    private void changeLight() {
        state = (state + 1) % 3;

        int delay;
        if (state == 0) {
            delay = 2000;
        } else if (state == 1) {
            delay = 2000;
        } else {
            delay = 1000;
        }

        ((Timer) ((JComponent) this).getClientProperty("timer")).setDelay(delay);
        repaint();
    }

    @Override
    protected void paintComponent(Graphics g) {
        super.paintComponent(g);

        // Fundo
        g.setColor(Color.BLACK);
        g.fillRect(0, 0, getWidth(), getHeight());

        // Desliga todos
        Color redColor = Color.GRAY;
        Color yellowColor = Color.GRAY;
        Color greenColor = Color.GRAY;

        // Liga conforme estado
        if (state == 0) {
            redColor = Color.RED;
        } else if (state == 1) {
            greenColor = Color.GREEN;
        } else if (state == 2) {
            yellowColor = Color.YELLOW;
        }

        // Desenhar círculos
        g.setColor(redColor);
        g.fillOval(50, 50, 100, 100);

        g.setColor(yellowColor);
        g.fillOval(50, 160, 100, 100);

        g.setColor(greenColor);
        g.fillOval(50, 270, 100, 100);
    }

    public static void main(String[] args) {
        JFrame frame = new JFrame("Semáforo Visual");
        SemaforoApp panel = new SemaforoApp();

        frame.setSize(200, 400);
        frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        frame.add(panel);
        frame.setVisible(true);

        // Guardar o timer dentro do panel (para controle do delay)
        Timer timer = new Timer(2000, e -> panel.changeLight());
        panel.putClientProperty("timer", timer);
        timer.start();
    }
}

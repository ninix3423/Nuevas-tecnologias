import java.util.Scanner;

public class EncuestaElecciones {
    public static void main(String[] args) {
        Scanner entrada = new Scanner(System.in);

        int n, i;
        int votan = 0;
        int abstencion = 0;
        int p1 = 0, p2 = 0, p3 = 0;
        String respuesta;

        System.out.print("Ingrese la cantidad de personas encuestadas: ");
        n = entrada.nextInt();
        entrada.nextLine();

        for (i = 1; i <= n; i++) {
            System.out.println("\nPersona " + i);
            System.out.print("Va a votar? (si/no): ");
            respuesta = entrada.nextLine().toLowerCase();

            if (respuesta.equals("si")) {
                votan++;
                System.out.print("Por cual partido votara? (1, 2 o 3): ");
                int partido = entrada.nextInt();
                entrada.nextLine();

                if (partido == 1) p1++;
                else if (partido == 2) p2++;
                else if (partido == 3) p3++;
                else System.out.println("Partido no valido");
            } else {
                abstencion++;
            }
        }

        double porcAbstencion = (abstencion * 100.0) / n;
        double porcVotan = (votan * 100.0) / n;
        double porcP1 = 0, porcP2 = 0, porcP3 = 0;

        if (votan > 0) {
            porcP1 = (p1 * 100.0) / votan;
            porcP2 = (p2 * 100.0) / votan;
            porcP3 = (p3 * 100.0) / votan;
        }

        int mayor = p1;
        int puesto = 1;
        if (p2 > mayor) { mayor = p2; puesto = 2; }
        if (p3 > mayor) { mayor = p3; puesto = 3; }

        System.out.println("\n===== RESULTADOS =====");
        System.out.println("El partido en primer lugar es el Partido " + puesto);
        System.out.println("Porcentaje de abstencion: " + porcAbstencion + " %");
        System.out.println("Porcentaje que SI votara: " + porcVotan + " %");
        System.out.println("Partido 1: " + porcP1 + " %");
        System.out.println("Partido 2: " + porcP2 + " %");
        System.out.println("Partido 3: " + porcP3 + " %");

        entrada.close();
    }
}
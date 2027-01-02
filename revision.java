import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

public class Revision {
    public static void main(String[] args) {
        //3,  make three lipsticks, add to ArrayList,
        Lipstick lipstick1 = new Lipstick("lip1", "brand1", 1.00);
        Lipstick lipstick2 = new Lipstick("lip2", "brand2", 2.00);
        Lipstick lipstick3 = new Lipstick("lip3", "brand3", 3.00);
        List<Lipstick> lipstickList = new ArrayList<>()
        lipstickList.add(lipstick1);
        lipstickList.add(lipstick2);
        lipstickList.add(lipstick3);
        //  Loop over them and print out the total price
        double total = 0;
        for (Lipstick lipstick : lipstickList) {
            total += lipstick.getPrice();
        }
        System.out.println(total);
        // 4, count lipsticks by brand in a hashmaop and print it
        
        System.out.println("Hashmap");
    }
}
interface Describable {
    // 2. declare the describe method
    String describe();
}

class Lipstick implements Describable{
    private String name;
    private String brand;
    private double price;

    // constructor
    public Lipstick(String name, String brand, double price) {
        this.name = name;
        this.brand = brand;
        setPrice(price);
    }

    // getter
    public String getName() {
        return this.name;
    }

    public String getBrand() {
        return this.brand;
    }

    public double getPrice() {
        return this.price;
    }

    // setPrice
    public void setPrice(double newPrice) {
        if (newPrice < 0){
            throw new IllegalArgumentException("not a valid price");
        }
        this.price = newPrice;
    }

    // 2, its own describe method
    @Override
    public String describe(){
         return this.name + " by " + this.brand + ", for £" + String.format("%.2f", this.price);
    }
}
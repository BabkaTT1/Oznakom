package org.example.model.enums;

public enum CategoryType {
    CAKE("Торт", 900, 1),
    CUPCAKE("Капкейки", 130, 6),
    COOKIE("Печенье", 45, 10);

    private final String title;
    private final int basePrice;
    private final int minQuantity;

    CategoryType(String title, int basePrice, int minQuantity) {
        this.title = title;
        this.basePrice = basePrice;
        this.minQuantity = minQuantity;
    }

    public String getTitle() { return title; }
    public int getBasePrice() { return basePrice; }
    public int getMinQuantity() { return minQuantity; }
}
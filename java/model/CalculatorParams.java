package org.example.model;

import org.example.model.enums.CategoryType;

public class CalculatorParams {
    private CategoryType category;
    private double quantity;
    private String flavor = "classic";
    private boolean decor;
    private boolean urgent;
    private boolean inscription;
    private boolean berries;
    private boolean pack;

    // геттеры/сеттеры (опущены для краткости — IDE сгенерирует)
    public CategoryType getCategory() { return category; }
    public void setCategory(CategoryType category) { this.category = category; }
    public double getQuantity() { return quantity; }
    public void setQuantity(double quantity) { this.quantity = quantity; }
    public String getFlavor() { return flavor; }
    public void setFlavor(String flavor) { this.flavor = flavor; }
    public boolean isDecor() { return decor; }
    public void setDecor(boolean decor) { this.decor = decor; }
    public boolean isUrgent() { return urgent; }
    public void setUrgent(boolean urgent) { this.urgent = urgent; }
    public boolean isInscription() { return inscription; }
    public void setInscription(boolean inscription) { this.inscription = inscription; }
    public boolean isBerries() { return berries; }
    public void setBerries(boolean berries) { this.berries = berries; }
    public boolean isPack() { return pack; }
    public void setPack(boolean pack) { this.pack = pack; }
}
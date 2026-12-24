package org.example.model;

import org.example.model.enums.Role;
import java.math.BigDecimal;
import java.util.HashSet;
import java.util.Set;

public class Confectioner extends User {
    private BigDecimal rating = BigDecimal.ZERO;
    private String specialization;
    private Set<String> skills = new HashSet<>();

    public Confectioner(Long id, String login, String email, String specialization) {
        super(id, login, email, Role.CONFECTIONER);
        this.specialization = specialization;
    }

    public BigDecimal getRating() { return rating; }
    public void setRating(BigDecimal rating) { this.rating = rating; }
    public String getSpecialization() { return specialization; }
    public Set<String> getSkills() { return skills; }
    public void addSkill(String skill) { skills.add(skill); }

    @Override public String getDisplayName() {
        return "Кондитер: " + getLogin() + " (" + specialization + ")";
    }
}
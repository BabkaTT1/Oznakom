package org.example.model;

import org.example.exception.ValidationException;
import org.example.interfaces.Identifiable;
import org.example.interfaces.Validatable;
import java.time.LocalDateTime;
import java.util.regex.Pattern;

public class Request implements Identifiable, Validatable {
    private static final Pattern EMAIL =
            Pattern.compile("^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$");

    private Long id;
    private String category;
    private String email;
    private String phone;
    private String description;
    private LocalDateTime createdAt = LocalDateTime.now();

    public Request(Long id, String category, String email,
                   String phone, String description) {
        this.id = id;
        this.category = category;
        this.email = email;
        this.phone = phone;
        this.description = description;
    }

    @Override public Long getId() { return id; }
    public String getCategory() { return category; }
    public String getEmail() { return email; }
    public String getPhone() { return phone; }
    public String getDescription() { return description; }

    @Override
    public void validate() {
        if (isBlank(category) || isBlank(email)
                || isBlank(phone) || isBlank(description)) {
            throw new ValidationException("Пожалуйста, заполните все поля.");
        }
        if (!EMAIL.matcher(email).matches()) {
            throw new ValidationException("Проверьте адрес электронной почты.");
        }
        String digits = phone.replaceAll("\\D", "");
        if (digits.length() < 10) {
            throw new ValidationException("Проверьте номер телефона.");
        }
    }

    private boolean isBlank(String s) { return s == null || s.trim().isEmpty(); }
}
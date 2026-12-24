package org.example.model;

import org.example.interfaces.Identifiable;
import org.example.model.enums.Role;
import java.time.LocalDateTime;

public abstract class User implements Identifiable {
    private Long id;
    private String login;
    private String passwordHash;
    private String email;
    private Role role;
    private LocalDateTime registeredAt;

    protected User(Long id, String login, String email, Role role) {
        this.id = id;
        this.login = login;
        this.email = email;
        this.role = role;
        this.registeredAt = LocalDateTime.now();
    }

    @Override public Long getId() { return id; }
    public String getLogin() { return login; }
    public String getEmail() { return email; }
    public Role getRole() { return role; }
    public LocalDateTime getRegisteredAt() { return registeredAt; }

    public boolean authenticate(String rawPassword) {
        return this.passwordHash != null && this.passwordHash.equals(rawPassword);
    }

    public abstract String getDisplayName();
}
package org.example.model;

import org.example.model.enums.Role;
import java.util.ArrayList;
import java.util.List;

public class Admin extends User {
    private int accessLevel = 10;
    private List<String> moderatorFunctions = new ArrayList<>();

    public Admin(Long id, String login, String email) {
        super(id, login, email, Role.ADMIN);
    }

    public int getAccessLevel() { return accessLevel; }
    public List<String> getModeratorFunctions() { return moderatorFunctions; }

    @Override public String getDisplayName() { return "Администратор: " + getLogin(); }
}
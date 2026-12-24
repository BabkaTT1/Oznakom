package org.example.model;

import org.example.model.enums.Role;
import java.math.BigDecimal;

public class Customer extends User {
    private BigDecimal balance = BigDecimal.ZERO;

    public Customer(Long id, String login, String email) {
        super(id, login, email, Role.CUSTOMER);
    }

    public BigDecimal getBalance() { return balance; }
    public void setBalance(BigDecimal balance) { this.balance = balance; }

    @Override public String getDisplayName() { return "Заказчик: " + getLogin(); }
}
package org.example;

import org.example.exception.ValidationException;
import org.example.model.*;
import org.example.model.enums.CategoryType;
import org.example.service.*;

import java.math.BigDecimal;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        // 1. Пользователи (полиморфизм через User)
        List<User> users = List.of(
                new Customer(1L, "anna", "anna@mail.ru"),
                new Confectioner(2L, "ivan", "ivan@mail.ru", "Шоколадные торты"),
                new Admin(3L, "admin", "admin@mail.ru")
        );
        users.forEach(u -> System.out.println(u.getDisplayName()));

        // 2. Расчёт стоимости
        CalculatorParams params = new CalculatorParams();
        params.setCategory(CategoryType.CAKE);
        params.setQuantity(2);
        params.setFlavor("rich");
        params.setDecor(true);

        CalculatorService calc = new CalculatorService();
        CalculatorService.Result r = calc.calculateDetailed(params);
        System.out.println("Итого: " + r.total + " ₽");
        r.breakdown.forEach((k, v) -> System.out.println("  " + k + ": " + v));

        // 3. Валидация заявки
        Request req = new Request(10L, "Торт", "client@example.com",
                "+7 (999) 123-45-67", "Шоколадный торт на 10 человек");
        ValidationService vs = new ValidationService();
        try {
            vs.validate(req);
            System.out.println("Заявка корректна");
        } catch (ValidationException e) {
            System.out.println("Ошибка: " + e.getMessage());
        }

        // 4. Каталог
        CatalogService catalog = new CatalogService();
        Category cakes = catalog.getByKey("cakes");
        System.out.println(cakes.getTitle() + ", работ: " + cakes.getWorks().size());
        System.out.println("Вкусов: " + cakes.getFlavors().size());
    }
}
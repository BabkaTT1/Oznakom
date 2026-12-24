package org.example.service;

import org.example.model.Category;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

public class CatalogService {
    private final Map<String, Category> storage = new HashMap<>();

    public CatalogService() {
        storage.put("cakes", new Category(
                1L, "cakes", "Торты на заказ",
                List.of("images/cake1.jpg", "images/cake2.jpg"),
                Map.of(
                        "Коржи", List.of("Ванильный бисквит", "Шоколадный бисквит"),
                        "Кремы", List.of("Крем-чиз", "Шоколадный ганаш"),
                        "Декор", List.of("Живые цветы", "Ягоды"))));
        storage.put("cupcakes", new Category(
                2L, "cupcakes", "Капкейки",
                List.of("images/cupcake1.jpg", "images/cupcake2.jpg"),
                Map.of(
                        "Основа", List.of("Ванильная", "Шоколадная"),
                        "Крем", List.of("Крем-чиз", "Карамельный"))));
        storage.put("cookies", new Category(
                3L, "cookies", "Печенье ручной работы",
                List.of("images/cookie1.jpg", "images/cookie2.jpg"),
                Map.of(
                        "Виды", List.of("Овсяное", "Песочное"),
                        "Добавки", List.of("Орехи", "Изюм"))));
    }

    public Category getByKey(String key) {
        Category c = storage.get(key);
        if (c == null) throw new IllegalArgumentException("Категория не найдена: " + key);
        return c;
    }
}
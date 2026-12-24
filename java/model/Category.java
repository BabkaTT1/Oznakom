package org.example.model;

import org.example.interfaces.CatalogViewable;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;

public class Category implements CatalogViewable {
    private Long id;
    private String key;
    private String title;
    private List<String> works = new ArrayList<>();
    private Map<String, List<String>> flavors;

    public Category(Long id, String key, String title,
                    List<String> works, Map<String, List<String>> flavors) {
        this.id = id;
        this.key = key;
        this.title = title;
        this.works = works;
        this.flavors = flavors;
    }

    public String getKey() { return key; }
    public String getTitle() { return title; }
    @Override public Category getCategory() { return this; }
    @Override public List<String> getWorks() { return works; }
    @Override public List<String> getFlavors() {
        return flavors.values().stream().flatMap(List::stream).toList();
    }
    public Map<String, List<String>> getFlavorGroups() { return flavors; }
}
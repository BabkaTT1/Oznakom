package org.example.interfaces;

import org.example.model.Category;
import java.util.List;

public interface CatalogViewable {
    Category getCategory();
    List<String> getWorks();
    List<String> getFlavors();
}
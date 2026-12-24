package org.example.interfaces;

public interface Validatable {
    void validate() throws org.example.exception.ValidationException;
}
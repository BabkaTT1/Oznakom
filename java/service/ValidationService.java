package org.example.service;

import org.example.exception.ValidationException;
import org.example.interfaces.Validatable;
import org.example.model.Request;

public class ValidationService {
    public void validate(Request request) throws ValidationException {
        request.validate();
    }

    public void validate(Validatable v) throws ValidationException {
        v.validate();
    }
}
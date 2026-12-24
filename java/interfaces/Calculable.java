package org.example.interfaces;

import org.example.model.CalculatorParams;
import java.math.BigDecimal;

public interface Calculable {
    BigDecimal calculate(CalculatorParams params);
}
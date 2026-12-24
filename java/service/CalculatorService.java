package org.example.service;

import org.example.interfaces.Calculable;
import org.example.model.CalculatorParams;
import org.example.model.enums.CategoryType;
import java.math.BigDecimal;
import java.math.RoundingMode;
import java.util.LinkedHashMap;
import java.util.Map;

public class CalculatorService implements Calculable {
    private static final Map<String, BigDecimal> FLAVOR = Map.of(
            "classic", BigDecimal.ONE,
            "rich", new BigDecimal("1.2"),
            "premium", new BigDecimal("1.45"));

    public static class Result {
        public final BigDecimal total;
        public final Map<String, BigDecimal> breakdown;
        public Result(BigDecimal total, Map<String, BigDecimal> breakdown) {
            this.total = total;
            this.breakdown = breakdown;
        }
    }

    @Override
    public BigDecimal calculate(CalculatorParams p) {
        return calculateDetailed(p).total;
    }

    public Result calculateDetailed(CalculatorParams p) {
        CategoryType cat = p.getCategory();
        double qty = Math.max(cat.getMinQuantity(), p.getQuantity());
        BigDecimal base = BigDecimal.valueOf(qty * cat.getBasePrice());

        BigDecimal mult = FLAVOR.getOrDefault(p.getFlavor(), BigDecimal.ONE);
        BigDecimal withFlavor = base.multiply(mult);

        Map<String, BigDecimal> breakdown = new LinkedHashMap<>();
        breakdown.put("Основа", base);

        BigDecimal extra = BigDecimal.ZERO;
        if (p.isDecor()) {
            BigDecimal s = withFlavor.multiply(new BigDecimal("0.15"));
            extra = extra.add(s);
            breakdown.put("Сложный декор", s);
        }
        if (p.isUrgent()) {
            BigDecimal s = withFlavor.multiply(new BigDecimal("0.20"));
            extra = extra.add(s);
            breakdown.put("Срочный заказ", s);
        }
        if (p.isInscription()) {
            extra = extra.add(BigDecimal.valueOf(500));
            breakdown.put("Надпись на заказ", BigDecimal.valueOf(500));
        }
        if (p.isBerries()) {
            extra = extra.add(BigDecimal.valueOf(700));
            breakdown.put("Свежие ягоды", BigDecimal.valueOf(700));
        }
        if (p.isPack()) {
            extra = extra.add(BigDecimal.valueOf(400));
            breakdown.put("Подарочная упаковка", BigDecimal.valueOf(400));
        }

        BigDecimal total = withFlavor.add(extra).setScale(0, RoundingMode.HALF_UP);
        return new Result(total, breakdown);
    }
}
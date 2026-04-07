package com.demo.dietapp.controllers;

import com.demo.dietapp.dto.DietRequestDto;
import com.demo.dietapp.dto.DietResponseDto;
import com.demo.dietapp.service.DietService;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.List;

@RestController
@RequestMapping("/api/diet")
@RequiredArgsConstructor
@CrossOrigin(origins = "${cors.allowed.origins}")
public class DietController {

    private  final DietService dietService;

    @PostMapping("/recommend")
    public ResponseEntity<DietResponseDto> getRecommendation(
            @Valid @RequestBody DietRequestDto request) {
        DietResponseDto response = dietService.generateRecommendation(request);
        return ResponseEntity.ok(response);
    }

    @GetMapping("/history/{email}")
    public ResponseEntity<List<DietResponseDto>> getHistory(@PathVariable String email) {
        return ResponseEntity.ok(dietService.getHistory(email));
    }

    @GetMapping("/health")
    public ResponseEntity<String> health() {
        return ResponseEntity.ok("Spring Boot Diet API is running");
    }
}
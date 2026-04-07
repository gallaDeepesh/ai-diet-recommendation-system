package com.demo.dietapp.service;

import com.demo.dietapp.dto.DietRequestDto;
import com.demo.dietapp.dto.DietResponseDto;
import com.demo.dietapp.model.DietRecommendation;
import com.demo.dietapp.model.UserProfile;
import com.demo.dietapp.repository.DietRecommendationRepository;
import com.demo.dietapp.repository.UserProfileRepository;
import org.springframework.stereotype.Service;
import java.util.List;
import java.util.stream.Collectors;

@Service
public class DietService {

    private final UserProfileRepository userRepo;
    private final DietRecommendationRepository recommendationRepo;
    private final AiService aiService;

    public DietService(UserProfileRepository userRepo, DietRecommendationRepository recommendationRepo, AiService aiService) {
        this.userRepo = userRepo;
        this.recommendationRepo = recommendationRepo;
        this.aiService = aiService;
    }

    public DietResponseDto generateRecommendation(DietRequestDto request) {
        // Find or create user
        UserProfile user = userRepo.findByEmail(request.getEmail())
                .orElseGet(() -> {
                    UserProfile newUser = UserProfile.builder()
                            .name(request.getName())
                            .email(request.getEmail())
                            .age(request.getAge())
                            .gender(request.getGender())
                            .heightCm(request.getHeightCm())
                            .weightKg(request.getWeightKg())
                            .activityLevel(request.getActivityLevel())
                            .goal(request.getGoal())
                            .dietPreference(request.getDietPreference())
                            .healthConditions(request.getHealthConditions())
                            .build();
                    return userRepo.save(newUser);
                });

        // Calculate BMI locally for storage
        double heightM = request.getHeightCm() / 100.0;
        double bmi = Math.round((request.getWeightKg() / (heightM * heightM)) * 100.0) / 100.0;

        // Get AI recommendation
        String aiRecommendation = aiService.getRecommendation(request);

        // Parse daily calories from recommendation (rough extraction)
        int dailyCalories = extractCalories(aiRecommendation);

        // Save recommendation
        DietRecommendation recommendation = DietRecommendation.builder()
                .user(user)
                .recommendation(aiRecommendation)
                .bmi(bmi)
                .dailyCalories(dailyCalories)
                .build();
        DietRecommendation saved = recommendationRepo.save(recommendation);

        return DietResponseDto.builder()
                .recommendationId(saved.getId())
                .userName(user.getName())
                .userEmail(user.getEmail())
                .bmi(bmi)
                .bmiCategory(getBmiCategory(bmi))
                .dailyCalories(dailyCalories)
                .recommendation(aiRecommendation)
                .generatedAt(saved.getGeneratedAt())
                .build();
    }

    public List<DietResponseDto> getHistory(String email) {

        return userRepo.findByEmail(email)
                .map(user ->
                        recommendationRepo
                                .findByUserOrderByGeneratedAtDesc(user)
                                .stream()
                                .map(r -> DietResponseDto.builder()
                                        .recommendationId(r.getId())
                                        .userName(user.getName())
                                        .userEmail(user.getEmail())
                                        .bmi(r.getBmi())
                                        .bmiCategory(getBmiCategory(r.getBmi()))
                                        .dailyCalories(r.getDailyCalories())
                                        .recommendation(r.getRecommendation())
                                        .generatedAt(r.getGeneratedAt())
                                        .build()
                                )
                                .collect(Collectors.toList())
                )
                .orElse(List.of());
    }
    private String getBmiCategory(double bmi) {
        if (bmi < 18.5) return "Underweight";
        if (bmi < 25.0) return "Normal weight";
        if (bmi < 30.0) return "Overweight";
        return "Obese";
    }

    private int extractCalories(String text) {
        // Simple regex to find calorie number in AI response
        java.util.regex.Pattern p = java.util.regex.Pattern.compile("(\\d{3,4})\\s*kcal");
        java.util.regex.Matcher m = p.matcher(text);
        if (m.find()) return Integer.parseInt(m.group(1));
        return 2000; // default fallback
    }
}
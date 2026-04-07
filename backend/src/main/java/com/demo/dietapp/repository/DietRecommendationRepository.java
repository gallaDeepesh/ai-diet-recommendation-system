package com.demo.dietapp.repository;

import com.demo.dietapp.model.DietRecommendation;
import com.demo.dietapp.model.UserProfile;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import java.util.List;

@Repository
public interface DietRecommendationRepository extends JpaRepository<DietRecommendation, Long> {
    List<DietRecommendation> findByUserOrderByGeneratedAtDesc(UserProfile user);
}
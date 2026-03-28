package com.resumeanalyzer.dto;

import jakarta.validation.constraints.NotBlank;
import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class AnalysisRequest {

    private String resumeText;

    @NotBlank(message = "Job description is required")
    private String jobDescription;
}

package com.resumeanalyzer.dto;

import com.fasterxml.jackson.annotation.JsonProperty;
import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class NlpAnalysisRequest {

    @JsonProperty("resume_text")
    private String resumeText;

    @JsonProperty("job_description_text")
    private String jobDescription;
}

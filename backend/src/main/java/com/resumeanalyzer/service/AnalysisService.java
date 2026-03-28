package com.resumeanalyzer.service;

import com.resumeanalyzer.dto.AnalysisRequest;
import com.resumeanalyzer.dto.AnalysisResponse;
import com.resumeanalyzer.exception.ResumeParsingException;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.web.multipart.MultipartFile;

@Slf4j
@Service
public class AnalysisService {

    private final ResumeParserService resumeParserService;
    private final NlpService nlpService;

    public AnalysisService(ResumeParserService resumeParserService, NlpService nlpService) {
        this.resumeParserService = resumeParserService;
        this.nlpService = nlpService;
    }

    public AnalysisResponse analyzeWithFile(MultipartFile resumeFile, String jobDescription) {
        if (resumeFile == null || resumeFile.isEmpty()) {
            throw new IllegalArgumentException("Resume file is required when not providing resume text");
        }

        String resumeText = resumeParserService.parseResume(resumeFile);
        return performAnalysis(resumeText, jobDescription);
    }

    public AnalysisResponse analyzeWithText(AnalysisRequest request) {
        String resumeText = request.getResumeText();
        String jobDescription = request.getJobDescription();

        if (resumeText == null || resumeText.trim().isEmpty()) {
            throw new IllegalArgumentException("Resume text is required");
        }

        if (jobDescription == null || jobDescription.trim().isEmpty()) {
            throw new IllegalArgumentException("Job description is required");
        }

        resumeParserService.validateResumeText(resumeText);

        return performAnalysis(resumeText, jobDescription);
    }

    public AnalysisResponse analyzeWithFileOrText(MultipartFile resumeFile, String resumeText, String jobDescription) {
        if (jobDescription == null || jobDescription.trim().isEmpty()) {
            throw new IllegalArgumentException("Job description is required");
        }

        String finalResumeText;

        if (resumeFile != null && !resumeFile.isEmpty()) {
            log.debug("Parsing resume from file");
            finalResumeText = resumeParserService.parseResume(resumeFile);
        } else if (resumeText != null && !resumeText.trim().isEmpty()) {
            log.debug("Using provided resume text");
            finalResumeText = resumeText;
        } else {
            throw new IllegalArgumentException(
                    "Either resume file or resume text must be provided");
        }

        resumeParserService.validateResumeText(finalResumeText);

        return performAnalysis(finalResumeText, jobDescription);
    }

    private AnalysisResponse performAnalysis(String resumeText, String jobDescription) {
        log.debug("Starting analysis with resume text of length: {} and job description of length: {}",
                resumeText.length(), jobDescription.length());

        try {
            return nlpService.analyzeResume(resumeText, jobDescription);
        } catch (Exception e) {
            log.error("Error during analysis", e);
            throw e;
        }
    }
}

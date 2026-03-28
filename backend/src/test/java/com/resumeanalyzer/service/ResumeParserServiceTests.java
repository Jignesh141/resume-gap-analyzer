package com.resumeanalyzer.service;

import com.resumeanalyzer.exception.ResumeParsingException;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.mock.web.MockMultipartFile;
import org.springframework.web.multipart.MultipartFile;

import static org.junit.jupiter.api.Assertions.*;

class ResumeParserServiceTests {

    private ResumeParserService resumeParserService;

    @BeforeEach
    void setUp() {
        resumeParserService = new ResumeParserService();
    }

    @Test
    void testParseTextResume() {
        String content = "John Doe\nSoftware Engineer\nExperience: 5 years\nSkills: Java, Spring Boot, React";
        MultipartFile file = new MockMultipartFile(
                "resume",
                "resume.txt",
                "text/plain",
                content.getBytes()
        );

        String result = resumeParserService.parseResume(file);

        assertNotNull(result);
        assertTrue(result.contains("John Doe"));
        assertTrue(result.contains("Software Engineer"));
    }

    @Test
    void testParseEmptyFile() {
        MultipartFile file = new MockMultipartFile(
                "resume",
                "resume.txt",
                "text/plain",
                new byte[0]
        );

        assertThrows(IllegalArgumentException.class, () -> resumeParserService.parseResume(file));
    }

    @Test
    void testParseUnsupportedFileType() {
        MultipartFile file = new MockMultipartFile(
                "resume",
                "resume.exe",
                "application/octet-stream",
                "binary content".getBytes()
        );

        assertThrows(ResumeParsingException.class, () -> resumeParserService.parseResume(file));
    }

    @Test
    void testValidateResumeText() {
        String validText = "This is a valid resume with sufficient content";
        assertDoesNotThrow(() -> resumeParserService.validateResumeText(validText));
    }

    @Test
    void testValidateEmptyResumeText() {
        assertThrows(IllegalArgumentException.class, () -> resumeParserService.validateResumeText(""));
        assertThrows(IllegalArgumentException.class, () -> resumeParserService.validateResumeText(null));
    }

    @Test
    void testValidateShortResumeText() {
        assertThrows(IllegalArgumentException.class, () -> resumeParserService.validateResumeText("short"));
    }
}

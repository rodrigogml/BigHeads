<?php

declare(strict_types=1);

namespace BigHeads\Executor;

use BigHeads\Executor\Exception\InputValidationError;
use BigHeads\Executor\Exception\ConfigurationError;
use BigHeads\Executor\Execution\JsonData;
use BigHeads\Executor\Execution\Options;
use stdClass;

/** Insumos e opções de um trabalho, sem a configuração do transporte. */
final readonly class ExecutionRequest
{
    public string $workingDirectory;
    public ?string $specialistPath;
    public array $attachments;
    public array $additionalDirectories;
    private ?string $inputJson;

    public function __construct(
        public string $workId,
        public ?string $specialistId = null,
        ?string $specialistPath = null,
        string $workingDirectory = '.',
        array|stdClass|null $inputs = null,
        public ?string $prompt = null,
        public array $developerInstructions = [],
        public ?string $model = null,
        public ?string $reasoningEffort = null,
        public ?float $timeoutSeconds = null,
        public ?bool $structuredOutput = null,
        public ?array $allowedBlockTypes = null,
        array $additionalDirectories = [],
        array $attachments = [],
    ) {
        Options::text($workId, 'workId');
        if (($specialistId === null) === ($specialistPath === null)) {
            throw new ConfigurationError('Informe somente um de specialistId e specialistPath.');
        }
        if ($specialistId !== null) {
            Options::text($specialistId, 'specialistId');
        }
        $this->specialistPath = $specialistPath === null ? null : Options::path($specialistPath);
        Options::settings($model, $reasoningEffort, $timeoutSeconds);
        if (($inputs === null) === ($prompt === null)) {
            throw new InputValidationError('Informe somente um de inputs e prompt.');
        }
        if ($prompt !== null) {
            Options::text($prompt, 'prompt');
        }
        if (is_array($inputs) && array_filter(array_keys($inputs), 'is_int')) {
            throw new InputValidationError('inputs exige um objeto JSON.');
        }
        try {
            $this->inputJson = $inputs === null ? null : JsonData::snapshot((object) $inputs);
        } catch (\JsonException|\InvalidArgumentException) {
            throw new InputValidationError('inputs contém valor incompatível com JSON.');
        }
        $this->workingDirectory = Options::path($workingDirectory, resolve: true);
        $this->additionalDirectories = Options::paths($additionalDirectories, $this->workingDirectory);
        $this->attachments = Options::paths($attachments, $this->workingDirectory);
        Options::strings($developerInstructions, 'developerInstructions');
        if ($allowedBlockTypes !== null) {
            Options::strings($allowedBlockTypes, 'allowedBlockTypes');
        }
    }

    public function inputs(): ?stdClass
    {
        return $this->inputJson === null ? null : JsonData::copy($this->inputJson);
    }

    public function toArray(): array
    {
        return [
            'work_id' => $this->workId, 'specialist_id' => $this->specialistId,
            'specialist_path' => $this->specialistPath, 'working_directory' => $this->workingDirectory,
            'inputs' => $this->inputs(), 'prompt' => $this->prompt,
            'developer_instructions' => $this->developerInstructions,
            'model' => $this->model, 'reasoning_effort' => $this->reasoningEffort,
            'timeout_seconds' => $this->timeoutSeconds, 'structured_output' => $this->structuredOutput,
            'allowed_block_types' => $this->allowedBlockTypes,
            'additional_directories' => $this->additionalDirectories, 'attachments' => $this->attachments,
        ];
    }

    public static function fromArray(array $record): self
    {
        return new self(...JsonData::arguments($record, [
            'work_id', 'specialist_id', 'specialist_path', 'working_directory', 'inputs', 'prompt',
            'developer_instructions', 'model', 'reasoning_effort', 'timeout_seconds', 'structured_output',
            'allowed_block_types', 'additional_directories', 'attachments',
        ]));
    }

    public function __debugInfo(): array
    {
        return ['workId' => $this->workId, 'specialistId' => $this->specialistId];
    }
}

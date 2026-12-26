<?php

declare(strict_types=1);

namespace BigHeads\Executor;

use BigHeads\Executor\Catalog\PackageFiles;
use BigHeads\Executor\Exception\CatalogError;
use BigHeads\Executor\Exception\SpecialistNotFoundError;
use BigHeads\Executor\Execution\Options;
use Devium\Toml\Toml;
use Devium\Toml\TomlError;
use stdClass;

/** Resolve pacotes locais a cada consulta, sem compartilhar schemas mutáveis entre leituras. */
class SpecialistCatalog
{
    private const IDENTIFIER = '/\A[a-z0-9][a-z0-9_-]*\z/';
    private readonly array $roots;

    /** @param list<string>|string $catalogPaths Uma raiz ou uma lista de raízes locais. */
    public function __construct(array|string $catalogPaths = [])
    {
        $this->roots = Options::paths((array) $catalogPaths);
    }

    /**
     * @return list<Specialist> Pacotes ordenados pelo identificador.
     * @throws CatalogError Em caso de raiz ou pacote inválido ou de ID ambíguo.
     */
    public function listSpecialists(): array
    {
        return array_map($this->loadDirectory(...), array_values($this->index()));
    }

    /**
     * @throws SpecialistNotFoundError Se o identificador for inválido ou desconhecido.
     * @throws CatalogError Se a busca for ambígua ou o catálogo for inválido.
     */
    public function getSpecialist(string $id): Specialist
    {
        if (!preg_match(self::IDENTIFIER, $id)) {
            throw new SpecialistNotFoundError('Identificador de especialista inválido.');
        }
        $path = $this->index()[$id] ?? throw new SpecialistNotFoundError("Especialista {$id} não encontrado.");
        return $this->loadDirectory($path);
    }

    /**
     * Aceita também o caminho de um pacote externo às raízes configuradas.
     *
     * @throws CatalogError Se o diretório ou algum componente do pacote for inválido.
     */
    public function loadDirectory(string $directory): Specialist
    {
        clearstatcache(true);
        $directory = PackageFiles::directory(Options::path($directory));
        $prefix = $directory . DIRECTORY_SEPARATOR;
        try {
            $manifest = Toml::decode(PackageFiles::text($prefix . 'specialist.toml'));
        } catch (TomlError) {
            throw new CatalogError("Manifesto TOML inválido em {$directory}.");
        }
        $metadata = $manifest->specialist ?? null;
        $id = self::id($metadata);
        if ($id !== basename($directory)) {
            throw new CatalogError("O ID declarado deve coincidir com o nome do diretório em {$directory}.");
        }
        $version = $metadata->version ?? null;
        if (!is_int($version) || $version < 1) {
            throw new CatalogError("A versão de {$id} deve ser um inteiro positivo.");
        }
        $instructions = PackageFiles::text($prefix . 'specialist.md');
        if (!preg_match('/\S/u', $instructions)) {
            throw new CatalogError("Instruções do especialista {$id} vazias.");
        }
        $profile = $prefix . 'profile.png';
        PackageFiles::hasFile($profile);

        $works = [];
        foreach (self::entries($manifest, 'works') as $workId => $row) {
            $works[$workId] = new Work(
                id: $workId,
                category: self::text($row, 'category'),
                description: self::text($row, 'description'),
                startupPrompt: self::text($row, 'startup_prompt'),
                inputSchema: PackageFiles::schema($prefix . "input-schema.{$workId}.json"),
                outcomes: self::descriptions($row, 'outcomes'),
                outputs: self::descriptions($row, 'outputs'),
            );
        }
        return new Specialist(
            id: $id,
            name: self::text($metadata, 'name'),
            description: self::text($metadata, 'short_description'),
            version: $version,
            directory: $directory,
            profilePath: $profile,
            instructions: $instructions,
            outputSchema: PackageFiles::schema($prefix . 'output-schema.json'),
            works: $works,
        );
    }

    /** @return array<string, string> Identificadores e diretórios canônicos. */
    private function index(): array
    {
        clearstatcache(true);
        $paths = [];
        foreach ($this->roots as $root) {
            foreach ($this->packages(PackageFiles::directory($root)) as $directory) {
                $id = basename($directory);
                $previous = $paths[$id] ?? null;
                if ($previous !== null && $previous !== $directory) {
                    throw new CatalogError("Especialista {$id} ambíguo em {$previous} e {$directory}.");
                }
                $paths[$id] = $directory;
            }
        }
        ksort($paths, SORT_STRING);
        return $paths;
    }

    /** Um pacote pode aparecer diretamente na raiz ou em um único nível de agrupamento. */
    private function packages(string $root, bool $allowGroup = true): iterable
    {
        foreach (PackageFiles::directories($root) as $child) {
            if (PackageFiles::hasFile($child . DIRECTORY_SEPARATOR . 'specialist.toml')) {
                yield $child;
            } elseif ($allowGroup) {
                yield from $this->packages($child, false);
            }
        }
    }

    private static function text(mixed $table, string $key): string
    {
        $value = $table instanceof stdClass ? ($table->{$key} ?? null) : null;
        if (!is_string($value) || !preg_match('/\S/u', $value)) {
            throw new CatalogError("Campo textual obrigatório ausente ou vazio em {$key}.");
        }
        return $value;
    }

    private static function id(mixed $table): string
    {
        $id = self::text($table, 'id');
        if (!preg_match(self::IDENTIFIER, $id)) {
            throw new CatalogError('Identificador de especialista ou trabalho inválido.');
        }
        return $id;
    }

    /** @return iterable<string, stdClass> */
    private static function entries(stdClass $table, string $key): iterable
    {
        $rows = $table->{$key} ?? [];
        if (!is_array($rows) || !array_is_list($rows) || ($key !== 'outputs' && !$rows)) {
            throw new CatalogError("Lista inválida ou ausente em {$key}.");
        }
        $seen = [];
        foreach ($rows as $row) {
            $id = $key === 'works' ? self::id($row) : self::text($row, 'id');
            if (isset($seen[$id])) {
                throw new CatalogError("Identificador {$id} repetido em {$key}.");
            }
            $seen[$id] = true;
            yield $id => $row;
        }
    }

    private static function descriptions(stdClass $work, string $key): array
    {
        $descriptions = [];
        foreach (self::entries($work, $key) as $id => $item) {
            $descriptions[$id] = self::text($item, 'description');
        }
        return $descriptions;
    }
}

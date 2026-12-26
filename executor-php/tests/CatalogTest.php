<?php

declare(strict_types=1);

namespace BigHeads\Executor\Tests;

use BigHeads\Executor\Exception\CatalogError;
use BigHeads\Executor\Exception\ConfigurationError;
use BigHeads\Executor\Exception\SpecialistNotFoundError;
use BigHeads\Executor\Exception\WorkNotFoundError;
use BigHeads\Executor\SpecialistCatalog;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;
use RecursiveDirectoryIterator;
use RecursiveIteratorIterator;

final class CatalogTest extends TestCase
{
    private const MANIFEST = <<<'TOML'
        [specialist]
        id = "revisor"
        name = "Revisor"
        short_description = "Revisa documentos."
        version = 2

        [[works]]
        id = "review"
        category = "documentation"
        description = "Revisão de um documento."
        startup_prompt = """
        Revise o documento.
        Informe as pendências.
        """

        [[works.outcomes]]
        id = "approved"
        description = "Aprovado."

        [[works.outputs]]
        id = "report_path"
        description = "Local do relatório."
        TOML;

    private string $root;

    protected function setUp(): void
    {
        $this->root = __DIR__ . DIRECTORY_SEPARATOR . 'catalog-' . bin2hex(random_bytes(8));
        mkdir($this->root);
    }

    protected function tearDown(): void
    {
        $files = new RecursiveDirectoryIterator($this->root, RecursiveDirectoryIterator::SKIP_DOTS);
        foreach (new RecursiveIteratorIterator($files, RecursiveIteratorIterator::CHILD_FIRST) as $entry) {
            $entry->isDir() ? rmdir($entry->getPathname()) : unlink($entry->getPathname());
        }
        rmdir($this->root);
    }

    private function package(string $name = 'revisor'): string
    {
        $path = $this->root . '/' . $name;
        mkdir($path, 0700, true);
        $manifest = str_replace('"revisor"', '"' . basename($path) . '"', self::MANIFEST);
        file_put_contents($path . '/specialist.toml', "\xef\xbb\xbf" . $manifest);
        file_put_contents($path . '/specialist.md', "\xef\xbb\xbf# Instruções\r\n");
        foreach (['input-schema.review.json', 'output-schema.json'] as $filename) {
            file_put_contents($path . '/' . $filename, '{"type":"object","properties":{}}');
        }
        return realpath($path);
    }

    public function testPublishedCatalogCoversAllManifestsAndWorkSchemas(): void
    {
        $root = dirname(__DIR__, 2) . '/catalog';
        $expected = [];
        foreach (new RecursiveIteratorIterator(new RecursiveDirectoryIterator($root)) as $file) {
            if ($file->getFilename() === 'specialist.toml') {
                $expected[] = basename($file->getPath());
            }
        }
        sort($expected, SORT_STRING);
        self::assertNotEmpty($expected);
        $specialists = (new SpecialistCatalog([$root]))->listSpecialists();
        self::assertSame($expected, array_column($specialists, 'id'));
        foreach ($specialists as $specialist) {
            self::assertNotEmpty($specialist->works);
            $schemas = glob($specialist->directory . '/input-schema.*.json');
            $files = array_map(static fn($id) => "input-schema.{$id}.json", array_keys($specialist->works));
            self::assertEqualsCanonicalizing($files, array_map('basename', $schemas));
        }
    }

    public function testExplicitPackageWithoutRootsOrProfile(): void
    {
        $directory = $this->package();
        $catalog = new SpecialistCatalog();
        self::assertSame([], $catalog->listSpecialists());
        $specialist = $catalog->loadDirectory($directory);
        self::assertSame('revisor', $specialist->id);
        self::assertSame('Revisor', $specialist->name);
        self::assertSame('Revisa documentos.', $specialist->description);
        self::assertSame(2, $specialist->version);
        self::assertSame($directory, $specialist->directory);
        self::assertSame($directory . DIRECTORY_SEPARATOR . 'profile.png', $specialist->profilePath);
        self::assertSame("# Instruções\r\n", $specialist->instructions);

        $work = $specialist->getWork('review');
        self::assertSame('review', $work->id);
        self::assertSame('documentation', $work->category);
        self::assertSame('Revisão de um documento.', $work->description);
        self::assertSame("Revise o documento.\nInforme as pendências.\n", $work->startupPrompt);
        self::assertSame(['approved' => 'Aprovado.'], $work->outcomes);
        self::assertSame(['report_path' => 'Local do relatório.'], $work->outputs);

        $this->expectException(WorkNotFoundError::class);
        $specialist->getWork('missing');
    }

    public function testRootGroupAndNewPackagesOnNextRead(): void
    {
        $this->package('first/z');
        $this->package('second/GROUP/a');
        $this->package('second/examples/extra/ignored');
        touch($this->root . '/first/README.md');
        $group = $this->root . '/second/GROUP';
        $catalog = new SpecialistCatalog([$this->root . '/first', $this->root . '/second', $group, $group . '/..']);
        self::assertSame(['a', 'z'], array_column($catalog->listSpecialists(), 'id'));

        $path = $this->package('first/revisor');
        file_put_contents($path . '/specialist.toml', explode('[[works.outputs]]', self::MANIFEST)[0]);
        touch($path . '/profile.png');
        self::assertSame([], $catalog->getSpecialist('revisor')->getWork('review')->outputs);
        self::assertSame(['a', 'revisor', 'z'], array_column($catalog->listSpecialists(), 'id'));
    }

    public function testEditedSchemasDoNotLeakBetweenReads(): void
    {
        $this->package();
        $catalog = new SpecialistCatalog($this->root);
        $first = $catalog->getSpecialist('revisor');
        $first->outputSchema->properties->transient = true;
        $first->getWork('review')->inputSchema->properties->transient = true;
        $second = $catalog->listSpecialists()[0];
        self::assertEquals((object) [], $second->outputSchema->properties);
        self::assertEquals((object) [], $second->getWork('review')->inputSchema->properties);
    }

    public function testDuplicateIdRequiresExplicitPackage(): void
    {
        $this->package('first/revisor');
        $second = $this->package('second/GROUP/revisor');
        $catalog = new SpecialistCatalog([$this->root . '/first', $this->root . '/second']);
        self::assertSame($second, $catalog->loadDirectory($second)->directory);
        $this->expectException(CatalogError::class);
        $catalog->getSpecialist('revisor');
    }

    public function testInvalidRootConfiguration(): void
    {
        $this->expectException(ConfigurationError::class);
        new SpecialistCatalog(["x\0y"]);
    }

    public function testMissingRoot(): void
    {
        $this->expectException(CatalogError::class);
        (new SpecialistCatalog($this->root . '/missing'))->listSpecialists();
    }

    public function testFileCannotBePackageDirectory(): void
    {
        $file = $this->package() . '/specialist.md';
        $this->expectException(CatalogError::class);
        (new SpecialistCatalog())->loadDirectory($file);
    }

    public function testInvalidIdIsNeverResolvedAsPath(): void
    {
        $this->package();
        $this->expectException(SpecialistNotFoundError::class);
        (new SpecialistCatalog($this->root))->getSpecialist('../revisor');
    }

    public function testMissingSpecialist(): void
    {
        $this->expectException(SpecialistNotFoundError::class);
        (new SpecialistCatalog($this->root))->getSpecialist('missing');
    }

    public static function invalidPackages(): iterable
    {
        yield 'TOML inválido' => ['specialist.toml', '['];
        yield 'sem metadados' => ['specialist.toml', 'specialist = 42'];
        yield 'outro diretório' => ['specialist.toml', str_replace('revisor', 'other', self::MANIFEST)];
        yield 'trabalho inválido' => ['specialist.toml', str_replace('review', '../outside', self::MANIFEST)];
        yield 'nome vazio' => ['specialist.toml', str_replace('Revisor', '  ', self::MANIFEST)];
        yield 'versão booleana' => ['specialist.toml', str_replace('version = 2', 'version = true', self::MANIFEST)];
        yield 'sem resultados' => ['specialist.toml', explode('[[works.outcomes]]', self::MANIFEST)[0]];
        yield 'tabela no lugar de lista' => ['specialist.toml', str_replace(
            '[[works.outcomes]]',
            "outputs = {}\n[[works.outcomes]]",
            explode('[[works.outputs]]', self::MANIFEST)[0]
        )];
        yield 'trabalho repetido' => ['specialist.toml', self::MANIFEST . "\n[[works]]\nid=\"review\""];
        yield 'saída repetida' => ['specialist.toml', self::MANIFEST . "\n[[works.outputs]]\nid=\"report_path\""];
        yield 'instruções em branco' => ['specialist.md', "\n"];
        yield 'UTF-8 inválido' => ['specialist.md', "\xff"];
        yield 'schema em lista' => ['output-schema.json', '[]'];
        yield 'tipo inválido' => ['input-schema.review.json', '{"type":"unknown"}'];
        yield 'chave repetida' => ['output-schema.json', '{"type":"object","type":"number"}'];
        yield 'arquivo ausente' => ['input-schema.review.json', null];
    }

    #[DataProvider('invalidPackages')]
    public function testRejectInvalidPackage(string $filename, ?string $content): void
    {
        $path = $this->package() . '/' . $filename;
        $content === null ? unlink($path) : file_put_contents($path, $content);
        $this->expectException(CatalogError::class);
        (new SpecialistCatalog($this->root))->getSpecialist('revisor');
    }

    public function testRejectHardLinkedInstructions(): void
    {
        $directory = $this->package();
        link($directory . '/specialist.md', $this->root . '/alias.md');
        $this->expectException(CatalogError::class);
        (new SpecialistCatalog($this->root))->getSpecialist('revisor');
    }

    public function testRejectDirectoryRedirects(): void
    {
        $this->package();
        $alias = $this->root . '/alias';
        if (DIRECTORY_SEPARATOR === '\\') {
            // Junções independem do privilégio de criar links simbólicos no Windows.
            $process = proc_open([
                'powershell.exe', '-NoProfile', '-NonInteractive', '-Command',
                '$null=New-Item -ItemType Junction -Path alias -Target (Resolve-Path revisor) -ErrorAction Stop',
            ], [], $pipes, $this->root);
            self::assertSame(0, proc_close($process));
        } else {
            symlink($this->root . '/revisor', $alias);
        }
        $this->expectException(CatalogError::class);
        try {
            (new SpecialistCatalog($this->root))->listSpecialists();
        } finally {
            DIRECTORY_SEPARATOR === '\\' ? rmdir($alias) : unlink($alias);
        }
    }
}

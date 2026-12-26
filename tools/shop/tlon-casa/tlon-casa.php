<?php
/**
 * Plugin Name: Tlon Casa
 * Description: L'identità comune di tlon.it e dello shop: stile, barra di casa, parole dei libri. Disattivandolo lo shop torna com'era.
 * Version: 1.0.0
 * Author: Tlon
 * Requires PHP: 7.4
 */
if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

const TLON_CASA_SITO = 'https://www.tlon.it/';

/** L'indice del catalogo: da tlon.it una volta al giorno, dalla copia nel plugin se la rete manca. */
function tlon_casa_indice() {
	static $indice = null;
	if ( null !== $indice ) {
		return $indice;
	}
	$indice = get_transient( 'tlon_casa_indice' );
	if ( ! is_array( $indice ) || empty( $indice['parole'] ) ) {
		$risposta = wp_remote_get( TLON_CASA_SITO . 'assets/data/parole.json', array( 'timeout' => 4 ) );
		$indice   = 200 === (int) wp_remote_retrieve_response_code( $risposta ) ? json_decode( wp_remote_retrieve_body( $risposta ), true ) : null;
		if ( ! is_array( $indice ) || empty( $indice['parole'] ) || empty( $indice['libri'] ) ) {
			$indice = json_decode( file_get_contents( __DIR__ . '/parole.json' ), true );
		}
		set_transient( 'tlon_casa_indice', $indice, DAY_IN_SECONDS );
	}
	return $indice;
}

function tlon_casa_link_parola( $parola ) {
	return '<a href="' . esc_url( TLON_CASA_SITO . 'edizioni.html#parola-' . $parola['s'] ) . '">' . esc_html( $parola['n'] ) . '</a>';
}

/** Lo stile, dopo quello del tema. */
add_action( 'wp_enqueue_scripts', function () {
	wp_enqueue_style( 'tlon-casa', plugins_url( 'tlon-casa.css', __FILE__ ), array(), filemtime( __DIR__ . '/tlon-casa.css' ) );
}, 99999 );

/** La barra di casa, in cima a ogni pagina. */
add_action( 'wp_body_open', function () {
	$voci = array(
		'il-progetto.html'     => 'Il Progetto',
		'edizioni.html'        => 'Edizioni',
		'eventi-festival.html' => 'Eventi',
		'formazione.html'      => 'Formazione',
		'podcast.html'         => 'Podcast',
		'enciclopedia/'        => 'Enciclopedia',
	);
	echo '<nav class="casa-barra" aria-label="Tlon"><a class="casa-barra-casa" href="' . esc_url( TLON_CASA_SITO ) . '">Tlon.it</a>';
	foreach ( $voci as $dove => $nome ) {
		echo '<a href="' . esc_url( TLON_CASA_SITO . $dove ) . '">' . esc_html( $nome ) . '</a>';
	}
	echo '<a href="https://www.tlonletter.it">Tlonletter</a></nav>';
}, 5 );

/** Nella scheda di un libro: le sue parole, e la voce dell'Enciclopedia quando c'è. */
add_action( 'woocommerce_single_product_summary', function () {
	global $product;
	if ( ! is_a( $product, 'WC_Product' ) ) {
		return;
	}
	$indice = tlon_casa_indice();
	$i      = array_search( $product->get_slug(), array_column( $indice['libri'], 's' ), true );
	if ( false === $i ) {
		return;
	}
	$parole = array_filter( $indice['parole'], function ( $p ) use ( $i ) {
		return in_array( $i, $p['l'], true );
	} );
	$voci = $indice['libri'][ $i ]['v'];
	if ( ! $parole && ! $voci ) {
		return;
	}
	echo '<section class="casa-parole"><h2>Le parole di questo libro</h2>';
	if ( $parole ) {
		echo '<p class="casa-parole-elenco">' . implode( ' ', array_map( 'tlon_casa_link_parola', $parole ) ) . '</p>';
	}
	foreach ( $voci as $voce ) {
		echo '<p><a class="casa-voce" href="' . esc_url( TLON_CASA_SITO . 'enciclopedia/voce/' . $voce[0] . '/' ) . '">La voce «' . esc_html( $voce[1] ) . '» nell’Enciclopedia di Tlon</a></p>';
	}
	echo '</section>';
}, 45 );

/** Prima del piede: dall'indice, le parole maggiori. Mai in carrello e alla cassa. */
add_action( 'astra_footer_before', function () {
	if ( is_cart() || is_checkout() || is_account_page() ) {
		return;
	}
	$maggiori = array_filter( tlon_casa_indice()['parole'], function ( $p ) {
		return $p['w'] >= 5;
	} );
	echo '<section class="casa-indice"><h2>Da quale parola parti?</h2><p class="casa-parole-elenco">'
		. implode( ' ', array_map( 'tlon_casa_link_parola', $maggiori ) )
		. '</p><p><a class="casa-voce" href="' . esc_url( TLON_CASA_SITO . 'edizioni.html' ) . '">Apri l’indice analitico del catalogo</a></p></section>';
} );
